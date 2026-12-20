# build flask app for the web application : get-availeble-bets , get-match-odds , get-match-odds-by-id
from flask import Flask, jsonify
from driver import *
import json
from scraper import *

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper
app = Flask(__name__)
@app.route('/get-availeble-bets')
def get_availeble_bets():
    react_data = get_reactData()
    if react_data is None:
        return jsonify({'error': 'reactData not found'})
    return jsonify(react_data['events'])
@app.route('/get-match-odds')
def get_match_odds():
    react_data = get_reactData()
    if react_data is None:
        return jsonify({'error': 'reactData not found'})
    return jsonify(react_data['markets'])