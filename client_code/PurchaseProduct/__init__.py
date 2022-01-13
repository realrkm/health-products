from ._anvil_designer import PurchaseProductTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class PurchaseProduct(PurchaseProductTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    self.drop_down_product.items = [(row['Product'], row) for row in anvil.server.call_s('selectpurchasedproducts')]
    
  def button_close_click(self, **event_args):
    open_form('Main')

  def button_save_click(self, **event_args):
    purchasedate = self.date_picker_purchase.date
    product = self.drop_down_product.selected_value
    quantity = self.text_box_quantity_bought.text
    total = self.text_box_total.text
      
  def drop_down_product_change(self, **event_args):
    row =  self.drop_down_product.selected_value
    if self.text_box_quantity_bought.text:
      self.text_box_total.text = row['DistributorPrice'] * self.text_box_quantity_bought.text
      
  def text_box_quantity_bought_change(self, **event_args):
    row =  self.drop_down_product.selected_value
    if self.drop_down_product.selected_value:
      self.text_box_total.text = row['DistributorPrice'] * self.text_box_quantity_bought.text
      

  