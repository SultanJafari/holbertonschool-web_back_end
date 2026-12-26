#!/usr/bin/env python3
"""Helper function for pagination."""


def index_range(page: int, page_size: int) -> tuple:
    """Calculate the start and end indexes for a page."""
    start = (page - 1) * page_size
    end = start + page_size
    return (start, end)
