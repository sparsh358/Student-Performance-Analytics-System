def validate_student_id(student_id):
    """
    Ensures student_id is a positive integer
    """
    return isinstance(student_id, int) and student_id > 0


def dataframe_to_json(df):
    """
    Converts pandas DataFrame to JSON-friendly format
    """
    return df.to_dict(orient="records")


def error_response(message):
    """
    Standard error response format
    """
    return {"error": message}

