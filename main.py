from pack import Pack
from ui import CardGeneratorUI

pack = Pack("pack.json")
pack.load()

ui = CardGeneratorUI(pack)
ui.run()