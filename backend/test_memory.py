from backend.app.services.memory_service import *

save_fields({
    "name": "Radhika Sharma"
})

print(get_memory())

save_fields({
    "age": 22
})

print(get_memory())