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

place = "C:\\Users\\User\\AppData\\Roaming\\PrismLauncher\\instances\\1.21.11\\minecraft\\resourcepacks\\Little Alchemist\\assets\\minecraft\\models\\custom\\elements"


for ind in range(1, 1329):
    try:
        data = []
        with open(os.path.join(place, f"{ind}.json"), 'r') as f:
            data = json.load(f)
            l0 = data["textures"]["layer0"] 
            l1 = data["textures"]["layer1"] 
            
            data["textures"]["layer0"] = l1
            data["textures"]["layer1"] = l0
        json.dump(data, open(os.path.join(place, f"{ind}.json"), 'w'), indent=4)
    except Exception as e:
        print(f"Error processing {ind}.json: {e}")
        
