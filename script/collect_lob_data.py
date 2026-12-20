import argparse
from src.bfxapi.lob_recorder import LobRecorder

if __name__ == "__main__":
    desc = "Downloads and saves a sequence of orderbooks from exchange BitFinex."
    parser = argparse.ArgumentParser(description=desc)

    help_str = "The symbol to search collect data. Default is 'tBTCUSD'."
    parser.add_argument("--symbol", type=str, default="tBTCUSD", 
                        help=help_str)

    help_str = "The path to save data. Default is 'lob_data'."
    parser.add_argument("--path", type=str, default="lob_data", help=help_str)

    help_str = "Recording duration in seconds. Default is 7200"
    parser.add_argument("--duration", type=int, default=7200, help=help_str)
    
    args = parser.parse_args()

    lob_recorder = LobRecorder(args.symbol, 
                               saving_path = args.path, 
                               recording_duration=args.duration)
    lob_recorder.run()
