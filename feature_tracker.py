import json
import logging

logging.basicConfig(
    filename="harness.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def count_completed(features):
    return sum(
        1 for feature in features
        if feature["status"] == "complete"
    )


def mark_complete(features, feature_name):
    for feature in features:
        if feature["name"] == feature_name:
            feature["status"] = "complete"
            logging.info("Feature completed: %s", feature_name)
            return True

    logging.warning("Feature not found: %s", feature_name)
    return False


if __name__ == "__main__":
    with open("features.json", "r") as file:
        features = json.load(file)

    name = input("Enter feature name to complete: ")

    if mark_complete(features, name):
        with open("features.json", "w") as file:
            json.dump(features, file, indent=4)

        print("Feature updated!")
    else:
        print("Feature not found.")

    print("Completed features:", count_completed(features))