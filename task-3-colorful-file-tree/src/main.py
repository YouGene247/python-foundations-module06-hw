from pathlib import Path
import colorama
import sys

colorama.init()

DIR_EXCLUDES = ['venv']

def get_and_validate_path() -> Path:
    
    default_path = Path(".")
      
    try:
        path = Path(sys.argv[1])

        if not path.exists():
            raise FileNotFoundError
        
        if not path.is_dir():
            raise TypeError

    except IndexError:
        path = default_path
        print('No path specified. Using current working directory.')

    except FileNotFoundError:
        sys.exit('Path does not exist.')
    
    except TypeError:
        sys.exit('Specified path is a file, not directory.')

    except Exception as e:
        sys.exit(f"Couldn't parse path from arguments: {e}")

    return path


def print_tree(path: Path, indent_level: int) -> str:
    
    indent_symbol = "    "
    indent = indent_symbol * indent_level
        
    for item in path.iterdir():
        if item.is_file():
            print(f"{indent}{colorama.Fore.GREEN}{item.name}")
        
        elif item.is_dir():
            if item.name not in DIR_EXCLUDES:
                print(f"{indent}{colorama.Fore.BLUE}{item.name}/")
                indent_level += 1
                print_tree(item, indent_level)
            else:
                continue


def main():

    path = get_and_validate_path()

    colorama.Back.BLACK

    print(f"{colorama.Fore.GREEN}{path.resolve().name}/")
    print_tree(path, indent_level=1)


if __name__ == "__main__":
    main()