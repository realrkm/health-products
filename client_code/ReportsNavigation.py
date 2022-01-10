import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from .ProductsReport import ProductsReport
from .SalesReport import SalesReport


home_form = None


def get_form():
  if home_form is None:
    raise Exception("You must set the home form first.")    
  return home_form


#Load Products Report Form
def go_Products():
  form = get_form()
  form.load_component(ProductsReport())

  
#Load Sales Report Form
def go_Sales():
  form = get_form()
  form.load_component(SalesReport())
  
