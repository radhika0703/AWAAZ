conversation_memory = {}


def save_fields(fields):

    global conversation_memory

    for key, value in fields.items():

        if value is not None:
            conversation_memory[key] = value


def get_memory():

    return conversation_memory


def clear_memory():

    global conversation_memory

    conversation_memory = {}
def merge_memory(fields):

    memory = get_memory()

    merged = memory.copy()

    for key, value in fields.items():

        if value is not None:

            if key not in conversation_memory or conversation_memory[key] is None:
                conversation_memory[key] = value 

    return merged