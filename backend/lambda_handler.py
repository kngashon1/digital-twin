import sys
print("PYTHONPATH:", sys.path)

from mangum import Mangum
from server import app

handler = Mangum(app)
