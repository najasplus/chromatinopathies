from schema import book
import csv, pathlib
for i in range(1,6):
    w = book(i)
    for s in w.worksheets[7 if i==1 else 1:]:
        path = pathlib.Path('../cache')/f'{i}_{s.title.split()[0].replace("RG1_","")}.tsv'
        with path.open('w') as f:
            writer=csv.writer(f, delimiter='\t',lineterminator='\n')
            for row in s.values:
                if any(x is not None for x in row):
                    writer.writerow(row)
    print('extracted', i, flush=True)
