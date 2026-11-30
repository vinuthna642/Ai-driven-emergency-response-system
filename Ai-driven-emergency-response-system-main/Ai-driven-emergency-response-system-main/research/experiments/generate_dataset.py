from research.generators.dataset_generator import generate_dataset
if __name__=="__main__":
    path,count=generate_dataset(100)
    print("Dataset:",path)
    print("Rows:",count)
