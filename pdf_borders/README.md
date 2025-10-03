 PDF_Border_Frames

Add configurable frame/borders to all pages in your PDF

## Setup instructions

1. Install PyMuPDF pypi package:
```bash
pip install PyMuPDF
```

2. Run with default frame config:
```bash
python pdf_border_frame.py <path_to_pdf>
```

<br>
3. Run with custom config: <br>

| Flag      | Description         | Default |
|-----------|---------------------|---------|
| `--l`     | Left margin (pt)    | 15      |
| `--r`     | Right margin (pt)   | 15      |
| `--t`     | Top margin (pt)     | 15      |
| `--b`     | Bottom margin (pt)  | 15      |
| `--th`    | Frame thickness (pt)| 3       |


```bash
python pdf_border_frame.py --t 15 --b 15 --l 15 --r 15 --th 3 <path_to_pdf>
```


## Author
[sebrobalino](github.com/sebrobalino)