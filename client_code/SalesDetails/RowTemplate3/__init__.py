from ._anvil_designer import RowTemplate3Template
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import datetime

class RowTemplate3(RowTemplate3Template):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    self.drop_down_product.items = [(row['Product'], row ) for row in anvil.server.call('boughtProducts')]
    self.refresh()
    
  def refresh(self, **event_args):
    self.set_event_handler("x-refresh", self.refresh)
    
  def updateBalance(self, **event_args):
    row =  self.drop_down_product.selected_value
    if self.drop_down_product.selected_value and self.text_box_quantity.text and self.text_box_amount_paid.text >= 0:
      self.lblBalance.text = (row['RetailPrice'] * self.text_box_quantity.text) - self.text_box_amount_paid.text
    elif self.drop_down_product.selected_value and self.text_box_quantity.text and self.text_box_amount_paid.text is None:
        self.lblBalance.text = row['RetailPrice'] * self.text_box_quantity.text
    else:
      self.lblBalance.text = None
  
  def drop_down_product_change(self, **event_args):
    self.refresh()
    self.updateBalance()
    
  def text_box_quantity_change(self, **event_args):
    if self.text_box_quantity.text is None:
      self.text_box_quantity.text = 0
    self.refresh()
    self.updateBalance()
    
  def text_box_amount_paid_change(self, **event_args):
    if self.text_box_amount_paid.text is None:
      self.text_box_amount_paid.text = 0
    self.refresh()
    self.updateBalance()
    
  def button_edit_click(self, **event_args):
   self.button_edit.visible = False
   self.data_row_panel_1.visible = True

  def button_save_click(self, **event_args):
    saledate = self.date_picker_1.date
    product = self.drop_down_product.selected_value
    quantity = self.text_box_quantity.text
    amountpaid = self.text_box_amount_paid.text
    customer = self.text_box_customer.text
    balance = self.lblBalance.text
    
    if saledate is None:
      alert("Please enter sale date to continue")
    elif saledate > datetime.date.today():
      alert("Sorry, future date not allowed")
      self.date_picker_1.date = None
    elif product is None:
      alert("Please select product to continue")
    elif quantity is None:
      alert("Please enter quantity sold to continue")
    elif amountpaid is None:
      alert("Please enter amount paid to continue")
    elif saledate and product and quantity and amountpaid >= 0:
      anvil.server.call('updateSales',self.item, saledate,product,quantity,amountpaid,customer,balance)
      alert("Sales updated successfully")
      
      #Reopen form to sort and refresh purchase items
      open_form('SalesDetails')
    
