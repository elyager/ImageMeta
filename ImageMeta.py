from PIL import Image
from PIL.ExifTags import TAGS
from os import listdir, walk
from os.path import isfile, join
from datetime import datetime
from json import dump

def get_meta(data):
  if data == {}: return '####### NO DATA #####'

  # Format 2005:03:08 12:32:21
  creation_date = None
  initial_date = datetime(1970,1,1)
  date = data['DateTime'] if 'DateTime' in data else 'UNKNOW'
  date_seconds = 0

  if date is not 'UNKNOW':
    creation_date = datetime.strptime(date, "%Y:%m:%d %H:%M:%S")
    date_seconds = int((creation_date - initial_date).total_seconds())

  brand = data['Make'] if 'Make' in data else 'UNKNOW'
  model = data['Model'] if 'Model' in data else 'UNKNOW'
  
  return { 
    'date': date_seconds,
    'brand': brand,
    'model': model
  }

def get_exif(filepath):
  ret = {}
  i = Image.open(filepath)
  info = i._getexif()

  if info is None:
    print('None: {}'.format(filepath))
    return {}

  for tag, value in info.items():
      decoded = TAGS.get(tag, tag)
      ret[decoded] = value
  return ret

def main(start_path='.'):
  try:
    images_data = []
    
    for dirpath, dirnames, filenames in walk(start_path):
      if len(filenames) == 0:
        continue
      
      for f in filenames:
        # If is not a JPG Image, continue
        if not (f.lower().endswith(('.jpg', '.jpeg'))):
          continue

        filepath = join(dirpath, f)
        data = get_exif(filepath)
        
        meta = get_meta(data)
        images_data.append(meta)

    with open('images-data.json', 'w') as outfile:
      dump(images_data, outfile)
  except (Exception, AttributeError) as ex:
          print(ex)


if __name__ == '__main__':
  main('/Users/elyager/Pictures')