import argparse
import pandas as pd
import geojson

def main():
    parser = argparse.ArgumentParser(description='Convert XLSX file to GeoJSON')
    
    # Required argument
    parser.add_argument('file_name', help='Name of the file to process (without extension)')
    
    # Optional arguments with defaults
    parser.add_argument('--input-dir', default='./data/xlsx/', 
                       help='Input directory (default: ./data/xlsx/)')
    parser.add_argument('--output-dir', default='./output/geojson/',
                       help='Output directory (default: ./output/geojson/)')
    parser.add_argument('--date', default='20250728',
                       help='Date suffix for files (default: 20250728)')
    
    args = parser.parse_args()
    
    # Use the arguments in your code
    file_name = args.file_name
    input_dir = args.input_dir
    output_dir = args.output_dir
    date_suffix = args.date
    
    # Read XLSX file
    df = pd.read_excel(f'{input_dir}{file_name}_{date_suffix}.xlsx', engine='openpyxl')
    
    # Check required columns
    required_columns = ['站号', '经度', '纬度']
    if not all(col in df.columns for col in required_columns):
        raise ValueError(f"Excel 文件必须包含以下列: {required_columns}")
    
    # Construct GeoJSON FeatureCollection
    features = []
    for _, row in df.iterrows():
        feature = geojson.Feature(
            geometry=geojson.Point((row['经度'], row['纬度'])),
            properties={
                'radarcd': row['站号'],
                'name': row['站名'],
                'alias': row['简称'],
                'city': row['市'],
                'county': row['县'],
                'longitude': row['经度'],
                'latitude': row['纬度'],
                'altitude': row['海拔(米)']
            }
        )
        features.append(feature)
    
    feature_collection = geojson.FeatureCollection(features)
    
    # Save to file
    with open(f'{output_dir}{file_name}_{date_suffix}.geojson', 'w', encoding='utf-8') as f:
        geojson.dump(feature_collection, f, ensure_ascii=False, indent=4)
    
    print("GeoJSON 转换完成！")

if __name__ == "__main__":
    main()