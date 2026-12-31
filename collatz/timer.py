#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: GPL-3.0-or-later
"""
Created on Jan 1, 2024
Python code for the 3x+1 problem and sequencing.

Timer Class: A generic timer class for profiling.

License: GPL-3.0-or-later. See COPYING and COPYRIGHT.md.

@author: Aaron Solomon phapman
"""

import time

class Timer:
    """
    A Timer class that behaves like a stopwatch, allowing multiple start-stop cycles
    and accumulating the total elapsed time.

    Attributes:
        timers (dict): A dictionary storing the start times and states for each timer.
        elapsed_times (dict): A dictionary storing the accumulated elapsed times for each timer.
    """

    def __init__(self):
        """
        Initialize the Timer with empty dictionaries for timers and elapsed times.
        """
        self.timers = {}
        self.elapsed_times = {}

    def start(self, timer_id=1):
        """
        Start or resume the timer with a given ID.
        
        Args:
            timer_id (int): The ID of the timer to start or resume. Defaults to 1.
        """
        current_time = time.time() # do this first on principle, even though following will be fast.

        if timer_id in self.timers and self.timers[timer_id]['state'] == 'running':
            print("Running timer reset and restarted.")
            self.reset(timer_id)

        self.timers[timer_id] = {'start_time': current_time, 'state': 'running'}
        if timer_id not in self.elapsed_times:
            self.elapsed_times[timer_id] = 0

    def stop(self, timer_id=1):
        """
        Stop the timer with the given ID and accumulate the elapsed time.
        
        Args:
            timer_id (int): The ID of the timer to stop. Defaults to 1.

        Returns (float): the total elapsed time in seconds
        """
        current_time = time.time() # do this first on principle, even though following will be fast.

        if timer_id not in self.timers: 
            return 0

        if self.timers[timer_id]['state'] != 'running':
            print(f"Timer {timer_id} is already stopped.")
            return self.elapsed_times[timer_id]
        
        elapsed = current_time - self.timers[timer_id]['start_time']
        self.elapsed_times[timer_id] += elapsed
        self.timers[timer_id]['state'] = 'stopped'
        return self.elapsed_times[timer_id]


    def elapsed(self, timer_id=1):
        """
        Return the total elapsed time for the timer with the given ID.
        
        Args:
            timer_id (int): The ID of the timer. Defaults to 1.
        
        Returns:
            float: The total elapsed time in seconds for the timer.
        """
        current_time = time.time() # do this first on principle, even though following will be fast.
        
        if timer_id not in self.timers:
            return self.elapsed_times.get(timer_id, 0)
    
        elapsed_time = self.elapsed_times.get(timer_id, 0)
        if self.timers[timer_id]['state'] == 'running':
            elapsed_time += current_time - self.timers[timer_id]['start_time']
        
        return elapsed_time


    def reset(self, timer_id=1):
        """
        Reset the timer with the given ID. Stops the timer first.
        
        Args:
            timer_id (int): The ID of the timer to reset. Defaults to 1.
            
        Returns: 
            (float) elapsed time in seconds up to reset.
        """
        if timer_id in self.timers:
            elapsed = self.stop(timer_id)
            del self.timers[timer_id]
            del self.elapsed_times[timer_id]
            return elapsed
        else:
            return 0

    def end(self, timer_id=1):
        """
        stop the timer, print the total elapsed time and reset the timer.
        """

        print(f"Elapsed time: {self.reset(timer_id)}")




