import json
import os
import sys
import base64
import gzip
from io import BytesIO
from PIL import Image
import zipfile
import subprocess
import time

place = "C:\\Users\\User\\AppData\\Roaming\\PrismLauncher\\instances\\1.21.11\\minecraft\\resourcepacks\\Little Alchemist\\assets\\minecraft\\items\\textures"


for ind in range(1, 1329):
    text = {
        "model": {
            "type": "model",
            "model": f"custom/elements/{ind}",
        "tints": [
            {
                "type": "minecraft:map_color",
                "default": 16770533
            }
        ]
        }
    };
    json.dump(text, open(os.path.join(place, f"{ind}.json"), 'w'), indent=4)
