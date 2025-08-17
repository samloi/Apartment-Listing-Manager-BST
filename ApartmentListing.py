from Apartment import Apartment
from ApartmentListingNode import ApartmentListingNode

class ApartmentListing: 
    def __init__(self): 
        self.root = None
    
    def add_apartment(self,apartment): 
        if self.root is None: 
            self.root = ApartmentListingNode(apartment)
        else:
            self._add_apartment(self.root, apartment)

    def _add_apartment(self, node, apartment): 
        if apartment.location == node.location and apartment.size == node.size: 
            node.apartments.append(apartment)
        elif apartment.location < node.location or (apartment.location == node.location and apartment.size < node.size):
            if node.left: 
                self._add_apartment(node.left, apartment)
            else: 
                node.left = ApartmentListingNode(apartment)
        else: 
            if node.right: 
                self._add_apartment(node.right, apartment)

            else: 
                node.right = ApartmentListingNode(apartment)

            
    def does_apartment_exist(self, apartment):
        node = self._find_node(self.root, apartment.location, apartment.size)
        if node: 
            return apartment in node.apartments
        return False 
    
    def _find_node(self, node, location, size): 
        if node is None:
            return None
        if (location, size) < (node.location, node.size):
            left_child = node.left 
            return self._find_node(node.left, location, size)
        elif (location, size) > (node.location, node.size):
            right_child = node.right
            return self._find_node(node.right, location, size)
        else:
            return node
        
    def inorder(self): 
        return self._inorder(self.root)
    
    def _inorder(self, node): 
        if node is None: 
            return ""
        outcome = ""

        outcome += self._inorder(node.left)

        for apartment in node.apartments: 
            outcome += str(apartment) + "\n"

        outcome += self._inorder(node.right)

        return outcome
        

    def preorder(self): 
        return self._preorder(self.root)
    
    def _preorder(self, node): 
        if node is None:
            return ""
        
        outcome = ""
        for apartment in node.apartments: 
            outcome += str(apartment) + "\n"
        outcome += self._preorder(node.left)
        outcome += self._preorder(node.right)

        return outcome 
    
    def postorder (self): 
        return self._postorder(self.root)
    
    def _postorder(self, node): 
        if node is None: 
            return ""
        
        outcome = ""
        outcome += self._postorder(node.left)
        outcome += self._postorder(node.right)
        for apartment in node.apartments: 
            outcome += str(apartment) + "\n"

        return outcome 
    
    def get_best_apartment(self, location, size): 
        location = location.upper()
        current_node = self._find_node(self.root, location, size)

        if not current_node: 
            return None
        
        best_ap = None
        for apartment in current_node.apartments: 
            if (best_ap is None or (apartment.bedrooms > best_ap.bedrooms) or (apartment.bedrooms == best_ap.bedrooms and apartment.rent > best_ap.rent)):
                best_ap = apartment 

        return best_ap
    
    def get_worst_apartment(self, location, size): 
        location = location.upper()
        current_node = self._find_node(self.root, location, size)
        if not current_node: 
            return None
        
        worst_apt = None
        for apartment in current_node.apartments: 
            if (worst_apt is None or (apartment.bedrooms < worst_apt.bedrooms) or (apartment.bedrooms == worst_apt.bedrooms and apartment.rent < worst_apt.rent)): 
                worst_apt = apartment 

        return worst_apt
    
    def get_total_listing_price(self): 
        return self._get_total_listing_price(self.root)
    
    def _get_total_listing_price(self, node): 
        if node is None: 
            return 0 
        
        total_rent = 0 

        for apartment in node.apartments: 
            total_rent += apartment.rent 

        total_rent += self._get_total_listing_price(node.left)
        total_rent += self._get_total_listing_price(node.right)

        return total_rent  

