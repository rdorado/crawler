import os

def save_result_to_file(text, filepath_tuple, file_ext="txt"):
    filename = os.path.join(*filepath_tuple) + "." + file_ext
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(text)

def process_batch(src_folder_path, dest_folder_path, process, file_collect, file_ext="txt"):
    for countrydir in os.listdir(src_folder_path):
        country_path = os.path.join(src_folder_path, countrydir)
        for citydir in os.listdir(country_path):
            city_path = os.path.join(country_path, citydir)
            for sitename in os.listdir(city_path):
                site_path = os.path.join(city_path, sitename)
                for datedir in os.listdir(site_path):
                    date_path = os.path.join(site_path, datedir)
                    for filename in os.listdir(date_path):
                        file_path = os.path.join(date_path, filename)
                        if os.path.isfile(file_path):
                            result = process(file_path)
                            file_collect(result, (dest_folder_path, countrydir, citydir, sitename, datedir, filename), file_ext)