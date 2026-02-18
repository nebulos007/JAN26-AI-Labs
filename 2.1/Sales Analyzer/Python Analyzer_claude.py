import csv


class SalesAnalyzer:
    """
    A class to analyze sales data from a CSV file.
    
    This class provides methods to load sales data, calculate total sales,
    and identify the top-performing product.
    """
    
    def __init__(self, filename):
        """
        Initialize the SalesAnalyzer with a filename.
        
        Args:
            filename (str): Path to the CSV file containing sales data.
        """
        self.filename = filename
        self.data = []
    
    def load_data(self):
        """
        Load sales data from the CSV file.
        
        Reads the CSV file and stores the data in the instance variable.
        The CSV is expected to have 'product_name', 'price', and 'quantity' columns.
        
        Returns:
            list: A list of dictionaries containing the sales data.
        """
        self.data = []
        with open(self.filename, mode='r') as file:
            csv_reader = csv.DictReader(file)
            for row in csv_reader:
                self.data.append(row)
        return self.data
    
    def calculate_total_sales(self):
        """
        Calculate the total sales from all products.
        
        Computes the total revenue by multiplying price and quantity for each product
        and summing them up.
        
        Returns:
            float: The total sales amount.
        """
        if not self.data:
            self.load_data()
        
        total = 0.0
        for row in self.data:
            price = float(row['price'])
            quantity = int(row['quantity'])
            total += price * quantity
        
        return total
    
    def find_top_product(self):
        """
        Find the top-performing product by total sales revenue.
        
        Identifies which product has the highest total revenue
        (price × quantity).
        
        Returns:
            dict: A dictionary containing product details including 'product_name',
                  'price', 'quantity', and 'total_sales'.
        """
        if not self.data:
            self.load_data()
        
        top_product = None
        top_revenue = 0.0
        
        for row in self.data:
            price = float(row['price'])
            quantity = int(row['quantity'])
            revenue = price * quantity
            
            if revenue > top_revenue:
                top_revenue = revenue
                top_product = {
                    'product_name': row['product_name'],
                    'price': price,
                    'quantity': quantity,
                    'total_sales': revenue
                }
        
        return top_product


if __name__ == "__main__":
    sales_data_file = 'sales_data.csv'
    
    # Instantiate the SalesAnalyzer
    analyzer = SalesAnalyzer(sales_data_file)
    
    # Load the data
    analyzer.load_data()
    
    # Calculate and display total sales
    total_sales = analyzer.calculate_total_sales()
    print(f"Total sales from {sales_data_file}: ${total_sales:.2f}")
    
    # Find and display the top product
    top_product = analyzer.find_top_product()
    if top_product:
        print(f"Top product: {top_product['product_name']} "
              f"(${top_product['total_sales']:.2f})")
