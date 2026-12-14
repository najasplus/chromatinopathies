"""Loopback S3 adapter. Charge every upstream request including SDK retries."""

import hashlib
import os
import pickle
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import HTTPError
from urllib.parse import unquote
from urllib.request import Request, urlopen

import access

bucket = "cellxgene-census-public-us-west-2"
prefix = f"cell-census/{access.C['release']}/soma/"
mutex = threading.Lock()


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        path = unquote(self.path)
        if (
            not path.startswith(("/" + bucket + "/", "/" + bucket + "?"))
            or prefix not in path
        ):
            print("unexpected path", path[:170])
            return self.send_error(403)
        target = self.path[len(bucket) + 1 :]
        span = self.headers.get("Range", "")
        key = hashlib.sha256((self.command + target + span).encode()).hexdigest()
        file = access.cache / key
        if not file.exists():
            cap = 4096 if self.command == "HEAD" else 150000
            if span:
                a, b = map(int, span[6:].split("-"))
                cap = b - a + 1
            with mutex:
                if cap > 32000000 or access.used() + cap > 210000000:
                    print("SOMA cap", cap)
                    return self.send_error(403)
                access.reserve(cap)
            req = Request(
                f"https://{bucket}.s3.us-west-2.amazonaws.com" + target,
                headers={"Range": span} if span else {},
                method=self.command,
            )
            try:
                r = urlopen(req, timeout=30)
            except HTTPError as e:
                r = e
            with r:
                body = r.read(cap)
                headers = {
                    k: v
                    for k, v in r.headers.items()
                    if k.lower()
                    in [
                        "content-type",
                        "etag",
                        "last-modified",
                        "content-range",
                        "content-length",
                    ]
                }
                if self.command == "GET" and int(
                    headers.get("Content-Length", len(body))
                ) > len(body):
                    return self.send_error(403)
                result = r.status, headers, body
                if r.status in (200, 206, 404):
                    with mutex:
                        file.write_bytes(pickle.dumps(result))
        else:
            result = pickle.loads(file.read_bytes())
        status, headers, body = result
        self.send_response(status)
        for k, v in headers.items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    do_HEAD = do_GET


def main():
    access.cache = access.Path("private/soma")
    access.cache.parent.mkdir(exist_ok=True, mode=0o700)
    access.begin()
    import cellxgene_census as census

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    config = {
        "vfs.s3.scheme": "http",
        "vfs.s3.endpoint_override": f"127.0.0.1:{server.server_port}",
        "vfs.s3.use_virtual_addressing": "false",
        "vfs.s3.connect_max_tries": "1",
        "sm.compute_concurrency_level": "2",
        "sm.io_concurrency_level": "4",
        "soma.init_buffer_bytes": 2000000,
        "py.init_buffer_bytes": 2000000,
        "sm.mem.total_budget": "300000000",
    }
    with census.open_soma(uri=f"s3://{bucket}/{prefix}", tiledb_config=config) as c:
        print("opened")
        filt = f"dataset_id == '{access.C['dataset']}'"
        d = c["census_info"]["datasets"].read(value_filter=filt).concat().to_pandas()
        print(d.to_string())
        obs = c["census_data"]["homo_sapiens"].obs
        print(obs.schema.names)
        import numpy as np

        rna = c["census_data"]["homo_sapiens"].ms["RNA"]
        genes = list(access.C["genes"].values())
        var = (
            rna.var.read(
                value_filter=f"feature_id in {genes}",
                column_names=["soma_joinid", "feature_id", "feature_name"],
            )
            .concat()
            .to_pandas()
        )
        print(var)
        present = (
            rna["feature_dataset_presence_matrix"]
            .read(coords=([int(d.soma_joinid.iloc[0])], var.soma_joinid.tolist()))
            .tables()
            .concat()
        )
        print(present)
        print(obs.domain)
        loc = obs.read(
            coords=(list(range(0, obs.domain[0][1], 4000000)),),
            value_filter=filt,
            column_names=["soma_joinid"],
        ).concat()
        mid = loc["soma_joinid"][0].as_py()
        table = obs.read(
            coords=(slice(mid - 4000000, mid + 4000000),),
            value_filter=filt,
            column_names=["soma_joinid", "raw_sum", "nnz"],
        ).concat()
        totals = (
            table.select(["soma_joinid", "raw_sum", "nnz"])
            .to_pandas()
            .sort_values("soma_joinid")
        )
        print(totals.describe())
        if len(totals) != 4062980 or not (np.diff(totals.soma_joinid) == 1).all():
            raise ValueError("coverage")

        if (
            len(d) != 1
            or d.dataset_version_id.iloc[0] != "dd2564a6-27a0-433a-893c-72475e4a39fe"
            or d.collection_doi.iloc[0] != "10.1126/science.aba7721"
        ):
            raise ValueError("identity")
        if (
            dict(zip(var.feature_name, var.feature_id)) != access.C["genes"]
            or present.num_rows != 8
            or not all(present["soma_data"].to_pylist())
        ):
            raise ValueError("features")
        totals.to_pickle(access.cache / "sums")
        if "ALIGN" in os.environ:
            verify(obs, totals)
        if "PROBE_X" not in os.environ:
            return
        start = int(totals.soma_joinid.iloc[0]) + int(
            np.load(access.cache.parent / "1002.npy")[0]
        )
        x = rna.X["raw"]
        print("before X", access.used())
        batch = x.read(coords=(slice(start, start + 4),)).tables().concat().to_pandas()
        print(
            "after X",
            access.used(),
            batch.groupby("soma_dim_0").soma_data.sum().tolist(),
        )
        batch.to_pickle(access.cache / "check")


def verify(obs, totals):
    import numpy as np
    import pandas as pd

    keys = [
        "donor_id",
        "development_stage_ontology_term_id",
        "tissue_ontology_term_id",
        "cell_type_ontology_term_id",
        "assay",
        "suspension_type",
        "is_primary_data",
        "disease",
    ]
    df = pd.read_pickle(access.cache.parent / "obs")
    for start in range(0, len(df), 500000):
        stop = min(start + 500000, len(df))
        coords = slice(
            int(totals.soma_joinid.iloc[start]), int(totals.soma_joinid.iloc[stop - 1])
        )
        frame = (
            obs.read(coords=(coords,), column_names=["soma_joinid", *keys])
            .concat()
            .to_pandas()
            .sort_values("soma_joinid")
        )
        for key in keys:
            if not np.array_equal(
                frame[key].to_numpy(), df[key].iloc[start:stop].to_numpy()
            ):
                raise ValueError(f"alignment {key}")
        print("aligned", stop)


if __name__ == "__main__":
    main()
