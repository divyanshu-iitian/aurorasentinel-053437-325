# main.py
from core.engine import create_engine

def main():
    engine = create_engine()
    engine.start()

if __name__ == "__main__":
    main()