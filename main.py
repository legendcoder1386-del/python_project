print ( "in the name of god\nhi" )
import calculator as math
import file_manager
import os
try :
    main_py = os.path.join ( os.path.abspath ( __file__ ) )
    history_xlsx = os.path.join  ( os.path.abspath ( "history.xlsx" ) )
    fm = file_manager.File_History ( )
    all_opratin =  fm.load_history ( )
    p_calculator = math.Pro_Calculator ( 2 )
except FileNotFoundError :
    fm.save_history ( None )
    all_opratin =  fm.load_history ( )
    p_calculator = math.Pro_Calculator ( 2 )
print ("___calculator menu___\n")
while True :
    try :
        opration = input ( f"{main_py}>>> " ).lower ( )
        value = None
        match opration :
            case "help" :
                print("+(addition)\n-(subtraction)\n*(multiplication)\n/(division )\n//(remaining )\n^(power)\n%(percentage)\n**(square_root)\n||(absolute_value)\nhistory(open history menu)\nend(for close program)" \
                "select one of  opration (example: + ): ")
            case '+' :
                p_calculator.set_amount_number ( 2 )
                value = p_calculator.addition ( ) 
                print ( f"{value[0]} {value[1]} {value[2]} = {value[3]}" )
                all_opratin.append ( value )
            case '-' :
                p_calculator.set_amount_number ( 2 )
                value = p_calculator.subtraction ( ) 
                print ( f"{value[0]} {value[1]} {value[2]} = {value[3]}" )
                all_opratin.append ( value )
            case '*' :
                p_calculator.set_amount_number ( 2 )
                value = p_calculator.multiplication ( ) 
                print ( f"{value[0]} {value[1]} {value[2]} = {value[3]}" )
                all_opratin.append ( value )
            case '/' :
                p_calculator.set_amount_number ( 2 )
                value = p_calculator.division ( ) 
                print ( f"{value[0]} {value[1]} {value[2]} = {value[3]}" )
                all_opratin.append ( value )
            case '//' :
                p_calculator.set_amount_number ( 2 )
                value = p_calculator.remaining ( ) 
                print ( f"{value[0]} {value[1]} {value[2]} = {value[3]}" )
                all_opratin.append ( value )
            case '^' :
                p_calculator.set_amount_number ( 2 )
                value = p_calculator.power ( ) 
                print ( f"{value[0]} {value[1]} {value[2]} = {value[3]}" )
                all_opratin.append ( value )
            case '%' :
                p_calculator.set_amount_number ( 2 )
                value = p_calculator.percentage ( ) 
                print ( f"{value[0]} {value[1]} {value[2]} = {value[3]}" )
                all_opratin.append ( value )
            case '**' :
                p_calculator.set_amount_number ( 1 )
                value = p_calculator.square_root ( ) 
                print ( f"sqrt {value[0]} = {value [3]}" )
                all_opratin.append ( value )
            case '||' :
                p_calculator.set_amount_number ( 1 )
                value = p_calculator.absolute_value ( )
                print ( f"|{value[0]}| = {value[3]}" )
                all_opratin.append ( value )
            case "history" :
                print ( "___history menu___\n" )
                while True:
                    opration = input ( f"{history_xlsx}>>> " ).lower( )
                    match opration :
                        case "help" :
                            print ( "show(show all history)\nclear(clear history)\nsearch(search in history)\nback(back to calculator menu)\nexport(save as )" )
                        case "show" :
                            if all_opratin == [] :
                                print ( "there is no history" )
                            else :
                                print ( all_opratin )
                        case "search" :
                            search = str ( input ( "value for search: " ).lower ( ) )
                            fm.search_histroy ( search )
                        case "clear" :
                            fm.clear_history ( )
                            all_opratin.clear ( )
                        case "export" :
                                fm.export_file ( all_opratin )
                        case "back" :
                            print ("___calculator menu___\n")
                            break
                        case _:
                            print ( f"there is no opration with name { opration } for history" )
            case "end" :
                print ( "bye" )
                break
            case _ :
                print ( f"opeation with name ( {opration} ) do not exist" )
        fm.save_history ( all_opratin )
    except TypeError :
        pass