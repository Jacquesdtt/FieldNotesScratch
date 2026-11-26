import argparse

import uvicorn


def main():
    parser = argparse.ArgumentParser(description="Start the local Fieldnotes workbench.")
    parser.add_argument("--port", type=int, default=8767, help="local HTTP port (default: 8767)")
    arguments = parser.parse_args()
    uvicorn.run("app.main:app", host="127.0.0.1", port=arguments.port, access_log=False)


if __name__ == "__main__":
    main()
