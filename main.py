"""World's Worst Alarm Clock: Wake the Cat.

Mechanism note: the approved picture is shipped in this repository
as base64 text in image.b64, because the entry must be fully
self-contained and the program may read only files it ships. The
gag is effort against outcome: a tiny twin-bell alarm clock hauls
on a rope with both hands, bells shaking and sweat flying, winching
an orange cat roughly four times its size up in a crane sling whose
beam bends under the load. The cat sleeps through all of it,
smiling, paws and tail dangling, because the waking machine has
accidentally become a hammock. No caption and no text anywhere in
the picture, including on the clock face, so the joke has to read
from the two poses alone: maximum panic below, total peace above.
The image is 1024 by 1024 pixels and 509451 bytes, inside the
1024-pixel and 1 MiB gate. Revision note: the decoder strips all
whitespace before decoding, so image.b64 is wrapped in long lines;
the decoded picture is byte-for-byte the approved image either way.
"""

import base64
import os
from pathlib import Path


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    encoded = (Path(__file__).parent / "image.b64").read_text(
        encoding="ascii"
    )
    picture = base64.b64decode("".join(encoded.split()))
    (output_dir / "entry.png").write_bytes(picture)


if __name__ == "__main__":
    main()
