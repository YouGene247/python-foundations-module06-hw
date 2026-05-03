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
                name = res[0]
                salary = float(res[1])
                has_two_elements = True if len(res) == 2 else False
                has_name = True if len(name) > 0 else False
                has_salary = True if salary >= 0 else False # Unpaid volunteer work is possible

                is_line_valid = True if has_two_elements and has_name and has_salary else False
                
                if not is_line_valid:
                    raise ValueError
            
            except (ValueError, TypeError):
                print(f"Invalid data in line {line_number}: {line}")
                return False             
            
            except Exception as e:
                print(f"Unknown error occurred: {e}")
                return False 
            
        return True
       
    except FileNotFoundError:
        print("File not found!")
        return False


def calculate_salary(file: str) -> tuple:

    is_file_valid = validate_file(file)

    if is_file_valid:
        try:
            with open(file, mode='r', encoding='utf-8') as fh:
                lines = fh.readlines()

            salary_total = 0

            for line in lines:
                res = line.strip().split(',')
                salary = float(res[1])
                salary_total += salary

            salary_average = salary_total / len(lines)

            return (salary_total, salary_average)
                
        except Exception as e:
            print(f"Unknown error occurred: {e}")

    else:
        print("File is invalid")
        return (0,0)

try:
    total, average = calculate_salary("salary_file.txt")
    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average:.2f}")
except Exception as e:
    print(f"Unknown error occurred: {e}")