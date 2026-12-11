import os

LINE = (
    "500g gnocchi + 80g butter + 12 sage leaves: fry undisturbed in "
    "foaming butter till crisp and nutty-brown, sage crackling — "
    "tastes like a $28 bistro plate."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
