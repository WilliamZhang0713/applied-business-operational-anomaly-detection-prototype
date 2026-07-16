from src.data_generator import generate_data

def test_data():
 assert len(generate_data(10))==10
