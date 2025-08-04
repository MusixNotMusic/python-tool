import requests

def download_image(url, save_path):
    try:
        response = requests.get(url, stream=True)
        response.raise_for_status()  # 检查请求是否成功

        with open(save_path, 'wb') as file:
            for chunk in response.iter_content(1024):
                file.write(chunk)
        print(f"图片已成功下载到：{save_path}")
    except Exception as e:
        print(f"下载失败：{e}")

# 示例用法
token = 'pk.eyJ1IjoibXVzaXgiLCJhIjoiY2xwM29ldXpuMTYyMzJvcXU3ZWRyZHMzeCJ9.NLAhXDinvYbqHq2fPg4z6A'
sku = '101Pwhob2dLDs'
image_url =f'https://api.mapbox.com/raster/v1/mapbox.mapbox-terrain-dem-v1/10/835/396.webp?sku={sku}&access_token={token}'  # 替换为实际的图片URL
save_location = './output/dem/20.webp'       # 保存的文件名
download_image(image_url, save_location)