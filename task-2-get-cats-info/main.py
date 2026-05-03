def validate_file(file: str) -> bool:

    try:
        with open(file, mode='r', encoding='utf-8') as fh:
            lines = fh.readlines()

        if not lines:
            print("File is empty!")
            return False
        
        
        for line_number, line  in enumerate(lines):
            try:
                res = line.strip().split(',')

                cat_id = res[0]
                cat_name = res[1]
                cat_age = int(res[2])

                
                has_all_elements = True if len(res) == 3 else False
                has_cat_id = True if len(cat_id) > 0 else False
                has_cat_name = True if len(cat_name) > 0 else False
                has_cat_age = True if cat_age > 0 else False

                is_line_valid = True if has_all_elements and has_cat_id and has_cat_name and has_cat_age else False
                
                if not is_line_valid:
                    raise ValueError
            
            except (ValueError, TypeError) as e:
                print(f"Invalid data in line {line_number}: {line}. E {e}")
                return False             
            
            except Exception as e:
                print(f"Unknown error occurred: {e}")
                return False 
            
        return True
       
    except FileNotFoundError:
        print("File not found!")
        return False


def get_cats_info(file: str) -> list:
    
    is_file_valid = validate_file(file)

    if is_file_valid:
        try:
            with open(file, mode='r', encoding='utf-8') as fh:
                lines = fh.readlines()

            cats = []

            for line in lines:
                cat = {}

                res = line.strip().split(',')

                cat_id = res[0]
                cat_name = res[1]
                cat_age = res[2]

                cat["id"] = cat_id
                cat["name"] = cat_name
                cat["age"] = cat_age

                cats.append(cat)

            return cats
            
        except Exception as e:
            print(f"Unknown error occurred: {e}")

    else:
        print("File is invalid")
        return []

try:
    cats_info = get_cats_info("cats_file.txt")
    print(cats_info)
except Exception as e:
    print(f"Unknown error occurred: {e}")