full_dot = '●'
empty_dot = '○'

def create_character(character_name,strength,intelligence,charisma):
    
    # CHARACTER NAME VALIDATION

    is_string = isinstance(character_name,str)

    if not is_string:
        return "The character name should be a string"
    elif character_name == "":
        return "The character should have a name"
    elif len(character_name) > 10:
        return "The character name is too long"
    elif " " in character_name:
        return "The character name should not contain spaces"

    # STATS VALIDATION
    
    str_is_int = isinstance(strength,int)
    int_is_int = isinstance(intelligence,int)
    cha_is_int = isinstance(charisma,int)


    if (not str_is_int) or (not int_is_int) or (not cha_is_int):
        return "All stats should be integers"

    elif strength < 1 or intelligence < 1 or charisma < 1 :
        return "All stats should be no less than 1"

    elif strength > 4 or intelligence > 4 or charisma >4 :
        return "All stats should be no more than 4"
 
    elif (strength+intelligence+charisma) != 7:
        return "The character should start with 7 points"

    # CHARACTER NAME VERIFICATION BY BOOLEAN TEST

    verify_character_name = is_string and character_name !="" and len(character_name) <=10 and " " not in character_name

    # STATS VERIFICATION BY BOOLEAN TEST

    verify_stats = (str_is_int and int_is_int and cha_is_int) and (strength >=1 and intelligence >=1 and charisma >=1) and (strength <=4 and intelligence <=4 and charisma <=4) and (strength+intelligence+charisma ==7)
    
    #RESULT DISPLAY

    if verify_character_name and verify_stats:
        return f"{character_name}\nSTR {full_dot * strength}{empty_dot*(10-strength)}\nINT {full_dot * intelligence}{empty_dot*(10-intelligence)}\nCHA {full_dot * charisma}{empty_dot*(10-charisma)}"

    
print(create_character("ren",4,2,1))