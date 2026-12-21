# Manager Class to manage the JSON file with all the urls of the user.
import json
from pathlib import Path


class UrlManager:
    
    # initialization
    def __init__(self, directory):

        self.directory = Path(directory)
        self.file_path = self.directory / "urls.json"
        self.urls = {}

        self.load_urls()

    # URL management (KEY = url_id)
    def add_url(self, url_id, name, url):

        url_id = url_id.strip()
        name = name.strip()
        url = url.strip()

        if url_id != "" and name != "" and url != "":

            if url_id not in self.urls:

                self.urls[url_id] = {"name": name, "url": url}
                self.save_urls()
            
            else:
                raise KeyError(f"There is already a url related to: {url_id}")
        else:
            raise ValueError("You cannot add nothing.")

    def remove_url(self, url_id):

        url_id = url_id.strip()

        if url_id != "":
            if url_id in self.urls:
            
                del self.urls[url_id]
                self.save_urls()
            else:
                raise KeyError(f"There is no {url_id} to remove.")
        else:
            raise ValueError("There is nothing to remove.")

    def get_url(self, url_id):

        if url_id in self.urls:
            return self.urls[url_id]
        
        raise KeyError(f"No {url_id} found.")

    # get all the contents of the dictionary with the urls
    def get_urls(self):
        return self.urls

    # persistence
    def load_urls(self):

        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                data_file = json.load(f)
                self.urls = data_file
        except FileNotFoundError:
            self.urls = {}

    def save_urls(self):

        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(self.urls, f, indent=4)
