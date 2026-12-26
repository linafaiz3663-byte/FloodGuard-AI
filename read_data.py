
import xarray as xr
import os

folder = r"C:\Users\HP\Downloads"

for root, dirs, files in os.walk(folder):
    nc_files = [f for f in files if f.endswith(".nc4")]
    if nc_files:
        ds = xr.open_dataset(os.path.join(root, nc_files[0]))
        rain = ds["precipitation"]

        print("RAINFALL UNIT:", rain.attrs.get("units"))
        print("RAINFALL DESCRIPTION:", rain.attrs.get("long_name"))
        print("MINIMUM:", float(rain.min()))
        print("MAXIMUM:", float(rain.max()))

        ds.close()
        break

