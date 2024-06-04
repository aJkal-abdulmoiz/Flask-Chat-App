import utils.transport
import utils.session
from chatapp import create_app,socketio

app = create_app()

socketio.run(app)