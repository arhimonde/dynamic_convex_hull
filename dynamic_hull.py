import logging
import time
from geometry_math import HullMath

logger = logging.getLogger(__name__)

class DynamicHullManager:
    def __init__(self):
        self.points = []
        self.hull = []

    def insert_point(self, new_point):
        """
        Dynamically inserts a new point into the system.
        Logic:
        - If the point is inside the existing hull, it does nothing in O(h) time.
        - If it's outside, it finds the visible edges (tangents) and dynamically replaces 
          the "hidden" vertices with the new point.
        This achieves O(h) time (where h is the number of hull vertices), 
        which is strictly faster than a full O(n log n) static recalculation.
        """
        if new_point in self.points:
            return
            
        self.points.append(new_point)
        
        # Fallback to static O(n log n) calculation if the hull isn't fully formed (needs 3 points)
        if len(self.hull) < 3:
            self.hull = HullMath.compute_static_hull(self.points)
            return

        h = len(self.hull)
        
        # Calculate cross products for all edges against the new point
        cross_products = []
        for i in range(h):
            cp = HullMath.cross_product(self.hull[i], self.hull[(i + 1) % h], new_point)
            cross_products.append(cp)
            
        # A point is strictly outside if it is to the right of ANY directed edge
        # (A negative cross product indicates a clockwise right-turn)
        is_outside = any(cp < 0 for cp in cross_products)
        
        if not is_outside:
            # The point is strictly inside the polygon or exactly on an existing boundary.
            # We do nothing to the hull.
            return
            
        # Find all edges that are "visible" from the new point.
        # We consider cp <= 0 as visible to elegantly overwrite collinear boundary points and keep the hull minimal.
        visible = [cp <= 0 for cp in cross_products]
        
        # Find the start of the visible edge chain
        start_idx = -1
        for i in range(h):
            # A transition from invisible (False) to visible (True)
            if visible[i] and not visible[(i - 1) % h]:
                start_idx = i
                break
                
        # If no transition is found, fallback to static recalculation (handles edge-case precision anomalies)
        if start_idx == -1:
            self.hull = HullMath.compute_static_hull(self.points)
            return
            
        # Find the end of the visible edge chain
        end_idx = start_idx
        while visible[(end_idx + 1) % h]:
            end_idx = (end_idx + 1) % h
            
        # Construct the new dynamic hull
        new_hull = []
        curr = (end_idx + 1) % h
        
        # Add all the invisible (kept) vertices
        while curr != start_idx:
            new_hull.append(self.hull[curr])
            curr = (curr + 1) % h
            
        # Add the start vertex of the visible chain (the lower tangent)
        new_hull.append(self.hull[start_idx])
        # Add the newly inserted point
        new_hull.append(new_point)
        
        self.hull = new_hull

    def delete_point(self, target_point):
        """
        Deletes a point from the active simulation.
        If the point is an internal coordinate (not forming the boundary), it is
        deleted seamlessly without touching the hull.
        If the point is an actual vertex of the convex hull, the polygon collapses
        and requires a full static O(n log n) recalculation to rebuild.
        """
        if target_point not in self.points:
            return
            
        self.points.remove(target_point)
        
        # If the deleted point is not part of the active hull perimeter,
        # we don't need to do any expensive geometric recalculations!
        if target_point not in self.hull:
            return
            
        # The target point was holding up the convex hull. It has collapsed.
        # We must fallback to the O(n log n) static rebuild.
        start_time = time.perf_counter()
        
        self.hull = HullMath.compute_static_hull(self.points)
        
        end_time = time.perf_counter()
        elapsed_ms = (end_time - start_time) * 1000
        print(f"[PERFORMANCE WARNING] Hull collapse! Static O(n log n) rebuild took {elapsed_ms:.4f} ms for {len(self.points)} points.")
