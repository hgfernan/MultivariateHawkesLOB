import argparse
from src.bfxapi.lob_data_converter import LobDataConverter


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Parse a path string to find occurrences of a symbol.")

    help_str = "Path where lob files are stored."
    parser.add_argument("--prefix_path", type=str, help=help_str)

    help_str = "Path where lob files are stored. Default 'lob_data'"
    parser.add_argument("--subdirectory", type=str, default="lob_data", help=help_str)
    
    args = parser.parse_args()

    lob_converter = LobDataConverter(args.prefix_path, args.subdirectory)
    lob_converter.convert_files()