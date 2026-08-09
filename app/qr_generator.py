import os
import uuid

import qrcode


QRCODE_DIR = 'qr-code'
os.makedirs(QRCODE_DIR, exist_ok=True)


def generate_qr(data: str) -> str:
    file_id = str(uuid.uuid4())
    output_path = os.path.join(QRCODE_DIR, f'{file_id}.png')


    qr = qrcode.make(data)
    qr.save(output_path)


    return output_path
