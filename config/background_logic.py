def get_background_logic():
    return r"""
    To edit the text found here, navigate to the 'config' directory and then edit the 'background_logic.py' file.
    
    ## 1. Background
    
    Erase this text and type a relevant description of the background of the workstream here.

    ## 2. Formulas

    Erase this text and type any relevant formulas here.

    ### 2.1 Example Subsection 1

    Here is an example of how to write math mode inline: $Example_{i,j}$. 
    Additionally, here is an example of how to write a math equation on it's own line:

    $$Value_{i,j} = Variable1_{i} * Variable2_{j}$$
    
    ### 2.2 Example Subsection 2

    Here is another example of a formula on it's own line:

    $$TotalValue_{i} = \sum_j Value_{i,j}$$
    """
