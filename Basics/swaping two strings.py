def swap_two_strings(str1, str2)->str:
          # Swapping the two strings using tuple unpacking
          str1, str2 = str2, str1
          return str1, str2


if __name__ == "__main__":
          string1 = input("Enter the first string: ")
          string2 = input("Enter the second string: ")
          
          swapped_string1, swapped_string2 = swap_two_strings(string1, string2)
          print(f"After swapping:\nFirst string: {swapped_string1}\nSecond string: {swapped_string2}")