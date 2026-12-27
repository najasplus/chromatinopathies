from pathlib import Path
import io, zipfile, openpyxl, csv

def book(i):
    if i == 0:
        data = Path('../cache/awsFig/body').read_bytes()
    else:
        with zipfile.ZipFile('../cache/aws/body') as z:
            data = z.read(f'Schwarz_et_al._Table_{i}.xlsx')
    return openpyxl.load_workbook(io.BytesIO(data), read_only=True, data_only=True)

if __name__ == '__main__':
    with open('results/schema.tsv','w') as f:
        out = csv.writer(f, delimiter='\t',lineterminator='\n')
        out.writerow(['table','sheet','columns','header_strings_only'])
        for i in range(14):
            wb = book(i)
            for s in wb:
                row = next(s.values,())
                labels = [str(x) for x in row[:24] if isinstance(x,str) and len(x)<80] if i in (2,3,5) else []
                out.writerow([i,s.title,s.max_column,' | '.join(labels)])
            wb.close()
