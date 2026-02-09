import os
import sys
sys.path.insert(0, '.')

# Clear any cached modules
for module_name in list(sys.modules.keys()):
    if module_name.startswith('src'):
        del sys.modules[module_name]

# Now import the config
from src.core.config import settings
print('BETTER_AUTH_URL:', settings.BETTER_AUTH_URL)
print('FRONTEND_URL:', settings.FRONTEND_URL)
print('Type of BETTER_AUTH_URL:', type(settings.BETTER_AUTH_URL))

# Also print the raw env var
print('Raw BETTER_AUTH_URL from env:', os.environ.get('BETTER_AUTH_URL'))