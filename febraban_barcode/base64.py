import base64
from io import BytesIO
from pathlib import Path

from barcode import ITF
from barcode.writer import ImageWriter, SVGWriter


def base64_png(
    codigo_de_barras: str, linha_digitavel: str | None = None
) -> str:
    """Retorna a imagem PNG em base64, pronta para o `src` de uma tag `img`."""
    data = BytesIO()
    ITF(codigo_de_barras, writer=ImageWriter()).write(
        data,
        options={
            'module_width': float(0.3),
            'module_height': float(20),
            'font_size': 16,
            'text_distance': float(8),
            'center_text': True,
        },
        text=linha_digitavel,
    )
    bytes_values = data.getvalue()
    b64 = base64.b64encode(bytes_values).decode('utf-8')
    return 'data:image/png;charset=utf-8;base64,' + b64


def base64_svg(
    codigo_de_barras: str, linha_digitavel: str | None = None
) -> str:
    """Retorna a imagem SVG em base64, pronta para o `src` de uma tag `img`."""
    data = BytesIO()
    ITF(codigo_de_barras, writer=SVGWriter()).write(
        data,
        options={
            'module_width': float(0.3),
            'module_height': float(20),
            'font_size': 23,
            'text_distance': float(8),
            'center_text': True,
        },
        text=linha_digitavel,
    )
    bytes_values = data.getvalue()
    b64 = base64.b64encode(bytes_values).decode('utf-8')
    return 'data:image/svg+xml;charset=utf-8;base64,' + b64


def html_base64_img(filename: str | Path, base64: str) -> None:
    """Salva um arquivo HTML com a imagem em base64."""
    with open(filename, 'w') as f:
        f.write("<img src='{}'>".format(base64))
