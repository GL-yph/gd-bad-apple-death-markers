"""
This was used to find out which properties didn't have an alias in Nedit.
For this, i exported a few copies of the same level, containing only one object with minor tweaks in each one.
For each of the copies i launched this code and checked the differences in the output.
The output string follows the format:
{propertyId},{value},{propertyId},{value},...
So the output you're getting with this script should look like this:
1,3620,2,15,3,15,155,1,36,1,80,69,51,420,479,1,483,1,480,3,481,3

? More on the format in the source: https://boomlings.dev/resources/client/level-components/level-string
"""

import base64
import zlib

#? Function source: https://boomlings.dev/topics/levelstring_encoding_decoding
def decode_level(level_data: str, is_official_level: bool) -> str:
    if is_official_level:
        level_data = 'H4sIAAAAAAAAA' + level_data
    base64_decoded = base64.urlsafe_b64decode(level_data.encode())
    # window_bits = 15 | 32 will autodetect gzip or not
    decompressed = zlib.decompress(base64_decoded, 15 | 32)
    return decompressed.decode()

# your filename goes here
with open("Untitled 0.gdlvl", "r") as f:
    lvl_str = decode_level(f.read(), False)
    lvl_str = decode_level(lvl_str.replace("</s>", "<s>").split("<s>")[3], False).split(";")[-2]

print(lvl_str)