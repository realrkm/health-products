from ._anvil_designer import RowTemplate1Template
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class RowTemplate1(RowTemplate1Template):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.

  def button_edit_click(self, **event_args):
    self.l
    self.text_box_product.visible= False
    self.text_box_distributor_price.visible = False
    self.text_box_retail_price.visible=False
    self.button_edit.visible = False
    self.data_row_panel_save_details.visible=True

  def button_save_click(self, **event_args):
    oldproduct = self.text_box_product.text
    olddistributorprice = self.text_box_distributor_price.text
    oldretailprice = self.text_box_retail_price.text
    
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
      anvil.server.call_s('UpdateProducts', oldproduct.lower(), olddistributorprice, oldretailprice,product.lower(), distributorprice, retailprice)
      alert("Product updated successfully")
      self.data_row_panel_save_details.visible = False
      self.text_box_product.visible= True
      self.text_box_distributor_price.visible = True
      self.text_box_retail_price.visible = True
      self.button_edit.visible = False
    
      self.refresh_data_bindings()
      self.parent.raise_event('x-refresh-subjects')

  
