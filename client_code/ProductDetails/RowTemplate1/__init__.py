from ._anvil_designer import RowTemplate1Template
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from .. import ProductDetails

class RowTemplate1(RowTemplate1Template):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.

  def button_edit_click(self, **event_args):
    self.button_edit.visible = False
    self.data_row_panel_save_details.visible=True

  def button_save_click(self, **event_args):
    product = self.text_box_edit_product.text
    distributorprice = self.text_box_edit_distributor_price.text
    retailprice = self.text_box_edit_retail_price.text
    
    if product == '' or product.isspace():
      alert("Please enter edit product name to continue")
    elif distributorprice is None:
      alert("Please enter edit distributor price to continue")
    elif retailprice is None:
      alert("Please enter edit retail price to continue")
    elif product and distributorprice and retailprice:
      anvil.server.call_s('UpdateProducts', self.item, product.capitalize(), int(distributorprice), int(retailprice))
      alert("Product updated successfully")
      self.data_row_panel_save_details.visible = False
      self.button_edit.visible = True

      #self.refresh_data_bindings()
      #self.parent.raise_event('x-refresh-subjects')
      
      #reopen form to sort and refresh product details repeating panel
      open_form('ProductDetails')

  
