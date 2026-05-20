from pydrive.auth import GoogleAuth
from pydrive.drive import GoogleDrive
import re


gauth = GoogleAuth()
gauth.LocalWebserverAuth()

drive = GoogleDrive(gauth)

# Auto-iterate through all files that matches this query
file_list = drive.ListFile({'q': "'root' in parents"}).GetList()
for file1 in file_list:
    if re.search(".jpg", file1['title']):
        file6 = drive.CreateFile({'id': file1['id']})
        file6.GetContentFile(re.split(".jp", file1['title'])[0] + "_new.jpg")  # Download file

        print('title: {}, id: {}'.format(file1['title'], file1['id']))

    if re.search(".png", file1['title']):
        file6 = drive.CreateFile({'id': file1['id']})
        file6.GetContentFile(re.split(".pn", file1['title'])[0] + "_new.png")  # Download file

        print('title: {}, id: {}'.format(file1['title'], file1['id']))

# Paginate file lists by specifying number of max results
# for file_list in drive.ListFile({'maxResults': 10}):
#     print('Received {} files from Files.list()'.format(len(file_list))) # <= 10
#     for file1 in file_list:
#         print('title: {}, id: {}'.format(file1['title'], file1['id']))