import gportal
import json
import os
import getpass
import requests
from datetime import datetime, timedelta

start_time = datetime.strptime("2020-03-11T00:00:00", "%Y-%m-%dT00:00:00")
end_time = (start_time + timedelta(days=1)).strftime("%Y-%m-%dT00:00:00")

try:
    res = gportal.search(
        dataset_ids=['11001002'],  # l1r - see gportal.datasets()
        start_time=start_time,
        end_time=end_time,
        bbox=[-180, -90, 180, -50],  # doesn't matter, we get all footprints anyway
    )
except Exception as e:
    print(f"Error searching for data: {e}")

print(f"Matched for {start_time.strftime('%Y-%m-%d')}: {res.matched()}")

products = res.products()

# gportal.username = "kooala317"
# gportal.password = getpass.getpass()

scratch = "/scratch/alpine/yoko2261/"
# scratch = "C:\\Users\\yoko2261\\OneDrive - UCB-O365\\NERC-NSF\\AMSR\\"

for product in res.products():
    print(product.id)
    print(product.data_url)

    response = requests.get(product.data_url)
    print("done!")

    out_file = os.path.join(scratch, product.id)
    if os.path.exists(out_file) and os.path.getsize(out_file) > 0:
        print(f"file {out_file} exists, skipping download")
        return out_file

    os.makedirs(scratch, exist_ok=True)

    if response.status_code == 200:
        with open(out_file, 'wb') as file:
            file.write(response.content)
        print('File downloaded successfully')
        
    # gportal.download(products, local_dir="C:\\Users\\yoko2261\\OneDrive - UCB-O365\\NERC-NSF\\AMSR\\")