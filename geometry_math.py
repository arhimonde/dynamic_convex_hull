class HullMath:
    @staticmethod
    def cross_product(o, a, b):
        """
        Returns the 2D cross product of vectors OA and OB.
        Calculates: (A.x - O.x) * (B.y - O.y) - (A.y - O.y) * (B.x - O.x)
        
        Returns:
            Positive value: Counter-clockwise turn
            Negative value: Clockwise turn
            Zero: Collinear points
        """
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    @staticmethod
    def compute_static_hull(points):
        """
        Computes the convex hull of a set of 2D points using the Monotone Chain algorithm.
        Time Complexity: O(n log n) due to sorting.
        
        Returns an ordered list of points forming the convex polygon in counter-clockwise order.
        """
        # Convert to a set to remove duplicates, then sort lexicographically (by X, then Y)
        points = sorted(list(set(points)))
        
        # A convex hull isn't meaningful with fewer than 3 points
        if len(points) <= 2:
            return points
            
        # Build the lower hull
        lower = []
        for p in points:
            # If the sequence of the last two points and the new point doesn't make a counter-clockwise turn,
            # pop the last point from the hull.
            while len(lower) >= 2 and HullMath.cross_product(lower[-2], lower[-1], p) <= 0:
                lower.pop()
            lower.append(p)
            
        # Build the upper hull by iterating backwards
        upper = []
        for p in reversed(points):
            while len(upper) >= 2 and HullMath.cross_product(upper[-2], upper[-1], p) <= 0:
                upper.pop()
            upper.append(p)
            
        # Concatenate the lower and upper hulls.
        # The last point of each half is the first point of the other, so we omit the last point ([:-1]).
        return lower[:-1] + upper[:-1]
