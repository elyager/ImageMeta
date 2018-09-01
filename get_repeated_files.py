import os
import json

def get_images_file_names(start_path='.'):

  not_repeated = {}
  repeated = {}

  # Set dummy values
  not_repeated.setdefault('$archivoName$', []).append('..../.../.../ruta1')
  not_repeated.setdefault('$archivoName$', []).append('..../.../.../ruta2')

  for dirpath, dirnames, filenames in os.walk(start_path):
    if len(filenames) == 0:
      continue

    for idx, f in enumerate(filenames):
      if ('ZbThumbnail.info' in f
      or 'Thumbs.db' in f):
        continue
        
      fp = os.path.join(dirpath, f)
      for file_name, paths in not_repeated.items():
        # print('{}=={}'.format(file_name, f))
        if file_name == f:
          repeated.setdefault(f, []).append(fp)
          (repeated[file_name]).append(not_repeated[file_name][0])
      
      not_repeated.setdefault(f, []).append(fp)
      if idx == 10: break # break at 100


  return [not_repeated, repeated]


files_info = get_images_file_names('/Volumes/ADATA HD710/bk/Fotos/')

print(len(files_info[0].keys()))
print(len(files_info[1].keys()))

# create data.json file
with open('not-repetead.json', 'w') as outfile:
  json.dump(files_info[0], outfile)

with open('repeated.json', 'w') as outfile:
  json.dump(files_info[0], outfile)