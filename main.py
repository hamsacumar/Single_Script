import csv
import logging
from datetime import datetime



INPUT_FILE = "sales-data.csv"
OUTPUT_FILE = "below_average_price_per_sqft.csv"

LOG_FILE = "sales_analyzer.log"


logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)

def read_sales_data(file_path):

    try:
        logger.info("Reading CSV file")

        records = []

        with open(file_path, "r") as file:

            reader = csv.DictReader(file)

            for row in reader:

                # Data validation
                if (
                    row["price"] == "" or
                    row["sq__ft"] == ""
                ):
                    continue


                row["price"] = float(row["price"])
                row["sq__ft"] = float(row["sq__ft"])


                # Calculate price per square foot

                if row["sq__ft"] > 0:

                    row["price_per_sqft"] = (
                        row["price"] /
                        row["sq__ft"]
                    )

                    records.append(row)


        logger.info(
            f"{len(records)} records loaded"
        )

        return records


    except Exception as e:

        logger.error(
            f"Reading CSV failed: {e}"
        )

        raise


def calculate_average_price(records):

    total = 0

    for record in records:

        total += record["price_per_sqft"]


    average = total / len(records)


    logger.info(
        f"Average price/sqft: {average}"
    )


    return average

def filter_properties(
        records,
        average_price
):

    logger.info(
        "Filtering properties"
    )


    result = []


    for record in records:

        if (
            record["price_per_sqft"]
            <
            average_price
        ):

            result.append(record)


    logger.info(
        f"{len(result)} properties matched"
    )


    return result

def write_csv(records, file_path):

    try:

        logger.info(
            "Writing output CSV"
        )


        if not records:
            logger.warning(
                "No records to write"
            )
            return



        fields = [
            "street",
            "city",
            "zip",
            "state",
            "beds",
            "baths",
            "sq__ft",
            "type",
            "sale_date",
            "price",
            "latitude",
            "longitude"
        ]


        with open(
            file_path,
            "w",
            newline=""
        ) as file:


            writer = csv.DictWriter(
                file,
                fieldnames=fields
            )


            writer.writeheader()


            for record in records:

                writer.writerow(
                    {
                        field: record[field]
                        for field in fields
                    }
                )


        logger.info(
            "CSV generated successfully"
        )


    except Exception as e:

        logger.error(
            f"Writing CSV failed: {e}"
        )

        raise

def main():


    start_time = datetime.now()


    logger.info(
        "---- Application Started ----"
    )


    try:


        # Step 1
        data = read_sales_data(
            INPUT_FILE
        )


        # Step 2
        average = calculate_average_price(
            data
        )


        # Step 3
        filtered_data = filter_properties(
            data,
            average
        )


        # Step 4
        write_csv(
            filtered_data,
            OUTPUT_FILE
        )


        execution_time = (
            datetime.now()
            -
            start_time
        )


        logger.info(
            f"Completed in {execution_time}"
        )


        print(
            "Process completed successfully"
        )


    except Exception as e:


        logger.error(
            f"Application failed: {e}"
        )


        print(
            "Process failed"
        )



if __name__ == "__main__":

    main()