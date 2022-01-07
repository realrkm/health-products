from ._anvil_designer import ProductsTemplate
from anvil import *
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class Products(ProductsTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.

  def text_box_distributor_price_copy_pressed_enter(self, **event_args):
    """This method is called when the user presses Enter in this text box"""
    pass

