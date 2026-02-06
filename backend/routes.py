from . import app
import os
import json
from flask import jsonify, request, make_response, abort, url_for  # noqa; F401

SITE_ROOT = os.path.realpath(os.path.dirname(__file__))
json_url = os.path.join(SITE_ROOT, "data", "pictures.json")
data: list = json.load(open(json_url))

######################################################################
# RETURN HEALTH OF THE APP
######################################################################


@app.route("/health")
def health():
    return jsonify(dict(status="OK")), 200

######################################################################
# COUNT THE NUMBER OF PICTURES
######################################################################


@app.route("/count")
def count():
    """return length of data"""
    if data:
        return jsonify(length=len(data)), 200

    return {"message": "Internal server error"}, 500


######################################################################
# GET ALL PICTURES
######################################################################
@app.route("/picture", methods=["GET"])
def get_pictures():

    """Return all pictures in the data list"""
    # Return the data list as a JSON response with a 200 OK status
    return jsonify(data), 200

######################################################################
# GET A PICTURE
######################################################################
@app.route("/picture/<int:id>", methods=["GET"])
def get_picture_by_id(id):
    """Find a picture by its ID and return it"""
    # 1. Iterate through the global 'data' list
    for picture in data:
        # 2. Check if the 'id' in the dictionary matches the 'id' from the URL
        if picture['id'] == id:
            # 3. Return the found picture and a 200 OK status
            return jsonify(picture), 200
    
    # 4. If the loop finishes without finding the ID, return 404
    return jsonify({"message": "Picture not found"}), 404
######################################################################
# CREATE A PICTURE
######################################################################
@app.route("/picture", methods=["POST"])
def create_picture():
    """Extract picture data from request and append to data list"""
    # Extract the picture data from the request body
    new_picture = request.get_json()
    
    # Parse through the list to check if the id already exists
    for picture in data:
        if picture['id'] == new_picture['id']:
            # If id exists, return 302 with the specific message
            return jsonify({"Message": f"picture with id {new_picture['id']} already present"}), 302
            
    # Append the new picture to the data list
    data.append(new_picture)
    
    # Return the created picture with a 201 Created status
    return jsonify(new_picture), 201
######################################################################
# UPDATE A PICTURE
######################################################################
@app.route("/picture/<int:id>", methods=["PUT"])
def update_picture(id):
    """Update an existing picture record in the data list"""
    # 1. Extract the updated picture data from the request body
    updated_picture = request.get_json()
    
    # 2. Find the picture in the data list by its id
    for i, picture in enumerate(data):
        if picture['id'] == id:
            # 3. Update the item in the list with the incoming request
            data[i] = updated_picture
            # 4. Return the updated picture with a 200 OK status
            return jsonify(data[i]), 200
            
    # 5. If not found, send back 404 with the specific message
    return jsonify({"message": "picture not found"}), 404
######################################################################
# DELETE A PICTURE
######################################################################
@app.route("/picture/<int:id>", methods=["DELETE"])
def delete_picture(id):
    """Delete a picture record from the data list"""
    # 1. The id is already extracted from the URL via the <int:id> parameter
    
    # 2. Traverse the data list to find the picture by id
    for i, picture in enumerate(data):
        if picture['id'] == id:
            # 3. If the picture exists, delete it from the list
            data.pop(i)
            
            # 4. Return an empty body with HTTP 204 No Content
            return "", 204
            
    # 5. If the picture does not exist, return 404 with the specific message
    return jsonify({"message": "picture not found"}), 404
