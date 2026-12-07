

import sys 

def error_message_details(error):

    __,__,error_tb = sys.exc_info()
    if error_tb !=None:
        file_no = error_tb.tb_lineno
        filename = error_tb.tb_frame.f_code.co_filename
    else:
        file_no = "No Exception is Handling "
        filename = "No Exception handling"
    error_message = f"error message occured in [{filename}] at line number [{file_no}] with error message  [{str(error)}]"
    return error_message


    

class CustomException(Exception):

    def __init__(self,error):
        # super().__init__(error)
        self.error_message = error_message_details(error)
    def __str__(self):
        return self.error_message
