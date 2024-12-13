# from textual.app import App, ComposeResult

def frequency(a: str) -> str:
    from collections import Counter
    return Counter(a)

def replace(a: str, map: dict[str, str]) -> str:
    return ''.join(map.get(c, c) for c in a)

def graph(data: dict[str, int]) -> None:
    print("Graph:")
    for key, value in sorted(data.items()):
        bar = "#" * value
        max_value = max(data.values())
        percentage = (value / max_value) * 100
        bar = "#" * int(percentage // 1)
        print(f"\t{key}: {bar}")

def main():
    intake = input('Enter the string: ').lower()
    text = ''.join(c for c in intake if 'a' <= c <= 'z')
    print(frequency(text))
    graph(frequency(text))
    map = {}
    while True:
        print(replace(text, map))
        key = input('Enter the key: ') 
        value = input('Enter the value: ')
        map[key] = f"\033[31m{value}\033[m"

if __name__ == "__main__":
    main()