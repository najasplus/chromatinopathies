from inventory_c import velmeshev, config, keys, np, pd
import hashlib

df = velmeshev()
draws = []
for res in ["week", "band"]:
    df["stage"] = df[res]
    a = pd.read_csv("results/ref1_" + res + ".csv")
    for seed in config["seeds"]:
        rng = np.random.default_rng(seed)
        take = []
        for row in a.loc[a["pass"] & a.dataset.eq(config["cohort"]), keys].itertuples(
            index=False, name=None
        ):
            sub = df[
                (df.dataset == config["cohort"])
                & (df.stage == str(row[-2]))
                & (df.cell_type == row[-1])
            ]
            assert len(sub[keys].drop_duplicates()) == 1
            for j, (_, group) in enumerate(
                sub.groupby("donor_id", observed=True, sort=True)
            ):
                if len(group) < config["min_rows"]:
                    continue
                idx = rng.choice(group.index, min(len(group), config["cap"]), replace=False)
                take.extend(idx)
                draws.append((res, str(row[-2]), row[-1], seed, j, idx))
        print(
            res,
            seed,
            len(take),
            hashlib.sha256(np.array(sorted(take), dtype="<i8").tobytes()).hexdigest(),
        )
pd.to_pickle(draws, "private/draws")
print("union", len(set(np.concatenate([r[-1] for r in draws]))))
