import asyncio
import os

import aiohttp


API_HOST = 'https://cloud-api.yandex.net/'
API_VERSION = 'v1'
REQUEST_UPLOAD_URL = f'{API_HOST}{API_VERSION}/disk/resources/upload'
DOWNLOAD_LINK_URL = f'{API_HOST}{API_VERSION}/disk/resources/download'

AUTH_HEADERS = {'Authorization': f'OAuth {os.getenv('DISK_TOKEN')}'}


async def async_upload_file_to_disk(files):
    async with aiohttp.ClientSession() as session:
        tasks = [upload_file_and_get_url(session, file) for file in files]
        results = await asyncio.gather(*tasks)
    return results


async def upload_file_and_get_url(session, file):
    filename = file.filename
    remote_path = f'app:/{filename}'
    payload = {
        'path': remote_path,
        'overwrite': 'True'}

    async with session.get(
        REQUEST_UPLOAD_URL,
            headers=AUTH_HEADERS,
            params=payload) as response:
        response.raise_for_status()
        upload_data = await response.json()
        upload_url = upload_data['href']

    file_data = file.read()

    async with session.put(upload_url, data=file_data) as response:
        response.raise_for_status()

    params_download = {'path': remote_path}
    async with session.get(DOWNLOAD_LINK_URL,
                           headers=AUTH_HEADERS,
                           params=params_download) as response:
        response.raise_for_status()
        download_data = await response.json()
        download_url = download_data['href']
    return (filename, download_url)
