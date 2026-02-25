from flask import Blueprint, jsonify
import shutil

api_system = Blueprint('api_system', __name__)

@api_system.route('/disk', methods=['GET'])
def get_disk():
    usage = shutil.disk_usage('/')
    return jsonify({
        'total' : usage.total,
        'used' : usage.used,
        'free' : usage.free
    })