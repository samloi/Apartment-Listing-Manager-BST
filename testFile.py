from Apartment import Apartment 
from ApartmentListingNode import ApartmentListingNode
from ApartmentListing import ApartmentListing 

#ApartmentClass
def test_apartment_init(): 
    apt = Apartment("New York", 1200, 2, 3000)
    assert apt.location == "NEW YORK"
    assert apt.size == 1200
    assert apt.bedrooms == 2
    assert apt.rent == 3000

def test_apartment_gt_location(): 
    apt1 = Apartment("New Jersey", 1200, 2, 3000)
    apt2 = Apartment("Los Angeles", 1200, 2, 3000)
    assert apt1 > apt2

def test_apartment_gt_size(): 
    apt1 = Apartment("New Jersey", 1300, 2, 3000)
    apt2 = Apartment("New Jersey", 1200, 2, 3000)
    assert apt1 > apt2
    
def test_apartment_gt_bedrooms(): 
    apt1 = Apartment("New Jersey", 1200, 2, 2500)
    apt2 = Apartment("New Jersey", 1200, 2 , 2000)
    assert apt1 > apt2

def test_apartment_gt_rent():
    apt1 = Apartment("New York", 1200, 2, 3500)
    apt2 = Apartment("New York", 1200, 2, 3000)
    assert apt1 > apt2

def test_apartment_gt_location_same_size():
    apt1 = Apartment("New York", 1200, 2, 3000)
    apt2 = Apartment("Newark", 1200, 2, 3000)
    assert apt2 > apt1

def test_apartment_gt_location_same_size_bedrooms():
    apt1 = Apartment("New York", 1200, 2, 3000)
    apt2 = Apartment("New York", 1200, 3, 3000)
    assert apt2 > apt1

def test_apartment_gt_location_same_size_bedrooms_rent():
    apt1 = Apartment("New York", 1200, 2, 3500)
    apt2 = Apartment("New York", 1200, 2, 3000)
    assert apt1 > apt2


def test_apartment_lt_location(): 
    apt1 = Apartment("Los Angeles", 1200, 2, 3000)
    apt2 = Apartment("New York", 1200, 2, 3000)
    assert apt1 < apt2

def test_apartment_lt_size():
    apt1 = Apartment("New York", 1200, 2, 3000)
    apt2 = Apartment("New York", 1300, 2, 3000)
    assert apt1 < apt2

def test_apartment_lt_bedrooms(): 
    apt1 = Apartment("New Jersey", 1200, 2, 3000)
    apt2 = Apartment("New Jersey", 1200, 3, 3000)
    assert apt1 < apt2

def test_apartment_lt_rent(): 
    apt1 = Apartment("New Jersey", 1200, 2, 3000)
    apt2 = Apartment ("New York", 12000, 2 , 3500)
    assert apt1 < apt2

def test_apartment_lt_location_same_size():
    apt1 = Apartment("Newark", 1200, 2, 3000)
    apt2 = Apartment("New York", 1200, 2, 3000)
    assert apt2 < apt1

def test_apartment_lt_location_same_size_bedrooms():
    apt1 = Apartment("New York", 1200, 3, 3000)
    apt2 = Apartment("New York", 1200, 2, 3000)
    assert apt2 < apt1

def test_apartment_lt_location_same_size_bedrooms_rent():
    apt1 = Apartment("New York", 1200, 2, 3000)
    apt2 = Apartment("New York", 1200, 2, 3500)
    assert apt1 < apt2

def test_apartment_eq(): 
    apt1 = Apartment("New York", 1200, 2, 3000)
    apt2 = Apartment("New York", 1200, 2, 3000)
    assert apt1 == apt2

def test_apartment_eq_location(): 
    apt1 = Apartment("New York", 1200, 2, 3000)
    apt2 = Apartment("Los Angeles", 1200, 2, 3000)
    assert apt1 != apt2

def test_apartment_eq_size(): 
    apt1 = Apartment("New Jersey", 1200, 2, 3000)
    apt2 = Apartment("New Jersey", 1300, 2, 3000)
    assert apt1 != apt2

def test_apartment_neq_bedrooms():
    apt1 = Apartment("New Jersey", 1200, 2, 3000)
    apt2 = Apartment("New Jersey", 1200, 3, 3000)
    assert apt1 != apt2

def test_apartment_neq_rent():
    apt1 = Apartment("New York", 1200, 2, 3000)
    apt2 = Apartment("New York", 1200, 2, 3500)
    assert apt1 != apt2

def test_apartment_str():
    apartment = Apartment("New York", 1200, 2, 3000)
    assert str(apartment) == "Location: NEW YORK, Size: 1200 sqft, Bedrooms: 2, Rent: $3000"



#ApartmentListingNode
def test_init__():
    apt = Apartment("New Jersey", 1300, 2, 3000)
    node = ApartmentListingNode(apt)
    assert node.location == "NEW JERSEY"
    assert node.size == 1300
    assert node.apartments == [apt]
    assert node.parent is None
    assert node.left is None
    assert node.right is None 

def test_get_location():
    apt = Apartment("New Jersey", 1300, 2, 3000)
    node = ApartmentListingNode(apt)
    assert node.get_location() == "NEW JERSEY"

def test_get_size(): 
    apt = Apartment("New Jersey", 1300, 2, 3000)
    node = ApartmentListingNode(apt)
    assert node.get_size() == 1300

# Test for get_parent and set_parent methods
def test_parent_methods(): 
    apt1 = Apartment("New Jersey", 1300, 2, 3000)
    apt2 = Apartment("Los Angeles", 14000, 3, 3500)
    node1 = ApartmentListingNode(apt1)
    node2 = ApartmentListingNode(apt2)
    node2.set_parent(node1)
    assert node2.get_parent() == node1 

# Test for get_left and set_left methods
def test_left_methods(): 
    apt1 = Apartment("New Jersey", 1300, 2, 3000)
    apt2 = Apartment("Los Angeles", 14000, 3, 3500)
    node1 = ApartmentListingNode(apt1)
    node2 = ApartmentListingNode(apt2)
    node1.set_left(node2)
    assert node1.get_left() == node2

# Test for get_right and set_right methods
def test_right_methods(): 
    apt1 = Apartment("New Jersey", 1200, 2, 3000)
    apt2 = Apartment("Los Angeles", 1300,3,3500)
    node1 = ApartmentListingNode(apt1)
    node2 = ApartmentListingNode(apt2)
    node1.set_right(node2)
    assert node1.get_right() == node2

def test_get_apartments(): 
    apartment = Apartment("New Jersey", 1200, 2, 3000)
    node = ApartmentListingNode(apartment)
    assert node.get_apartments() == [apartment]

def test_str(): 
    apt = Apartment("New Jersey", 1300, 3, 4000)
    node = ApartmentListingNode(apt)
    assert str(node) == "Location: NEW JERSEY, Size: 1300 sqft, Bedrooms: 3, Rent: $4000\n"

#ApartmentListing
def test_init_(): 
    list = ApartmentListing()
    assert list.root is None

# Test for add_apartment method and _add_apartment helper method
def test_add_apartment():
    listing = ApartmentListing()
    apt1 = Apartment("New Jersey", 1200, 2, 4000)
    apt2 = Apartment("Los Angeles", 1300, 3,3500)
    apt3 = Apartment("Boston", 900 , 1 , 1500)
    apt4 = Apartment("Boston", 900, 1, 1600)
   
    listing.add_apartment(apt1)
    assert listing.root.location == "NEW JERSEY"
    assert listing.root.apartments == [apt1]
    
    listing.add_apartment(apt2)
    assert listing.root.left.location == "LOS ANGELES"
    assert listing.root.left.apartments == [apt2]

    listing.add_apartment(apt3)
    assert listing.root.left.left.location == "BOSTON"
    assert listing.root.left.left.apartments == [apt3]

    listing.add_apartment(apt4)
    assert listing.root.left.left.apartments == [apt3, apt4]

def test_add_apartment_root_none(): 
    listing = ApartmentListing()
    apt1 = Apartment ("New Jersey", 1200, 2, 4000)
    listing.add_apartment(apt1)
    assert listing.root.location == "NEW JERSEY"
    assert listing.root.apartments == [apt1]
    assert listing.root.left is None
    assert listing.root.right is None

def test_add_apartment_left():
    listing = ApartmentListing()
    apt1 = Apartment("New Jersey", 1200, 2, 4000)
    apt2 = Apartment("Los Gatos", 1300, 3, 3500)
    listing.add_apartment(apt1)
    listing.add_apartment(apt2)
    assert listing.root.location == "NEW JERSEY"
    assert listing.root.left.location == "LOS GATOS"
    assert listing.root.left.apartments == [apt2]
    assert listing.root.right is None

def test_add_apartment_right():
    listing = ApartmentListing()
    apt1 = Apartment("Los Gatos", 1300, 3, 3500)
    apt2 = Apartment("New Jersey", 1200, 2, 4000)
    listing.add_apartment(apt1)
    listing.add_apartment(apt2)
    assert listing.root.location == "LOS GATOS"
    assert listing.root.right.location == "NEW JERSEY"
    assert listing.root.right.apartments == [apt2]
    assert listing.root.left is None

def test_add_apartment_same_location_size():
    listing = ApartmentListing()
    apt1 = Apartment("Boston", 900, 1, 1500)
    apt2 = Apartment("Boston", 900, 1, 1600)
    listing.add_apartment(apt1)
    listing.add_apartment(apt2)
    assert listing.root.location == "BOSTON"
    assert listing.root.apartments == [apt1, apt2]
    assert listing.root.left is None
    assert listing.root.right is None

def test_add_apartment_left_subtree():
    listing = ApartmentListing()
    apt1 = Apartment("New York", 1200, 2, 4000)
    apt2 = Apartment("Los Angeles", 1300, 3, 3500)
    apt3 = Apartment("Boston", 900, 1, 1500)
    listing.add_apartment(apt1)
    listing.add_apartment(apt2)
    listing.add_apartment(apt3)
    assert listing.root.location == "NEW YORK"
    assert listing.root.left.location == "LOS ANGELES"
    assert listing.root.left.left.location == "BOSTON"
    assert listing.root.left.left.apartments == [apt3]

def test_add_apartment_right_subtree():
    listing = ApartmentListing()
    apt1 = Apartment("Los Angeles", 1300, 3, 3500)
    apt2 = Apartment("New York", 1200, 2, 4000)
    apt3 = Apartment("San Francisco", 1400, 4, 5000)
    listing.add_apartment(apt1)
    listing.add_apartment(apt2)
    listing.add_apartment(apt3)
    assert listing.root.location == "LOS ANGELES"
    assert listing.root.right.location == "NEW YORK"
    assert listing.root.right.right.location == "SAN FRANCISCO"
    assert listing.root.right.right.apartments == [apt3]


# Test for does_apartment_exist method
def test_does_apartment_exist(): 
    listing = ApartmentListing()
    apt1 = Apartment("New Jersey", 1200, 2, 3000)
    apt2 = Apartment("Los Angeles", 1300, 3, 3500)
    listing.add_apartment(apt1)
    listing.add_apartment(apt2)
    assert listing.does_apartment_exist(apt1) is True
    assert listing.does_apartment_exist(apt2) is True
    apt3 = Apartment("Boston", 900, 1, 1500)
    assert listing.does_apartment_exist(apt3) is False

# Test for _find_node helper method
def test_find_node_none(): 
    listing = ApartmentListing()
    outcome = listing._find_node(None, "NEW JERSEY", 1200)
    assert outcome is None

def test_find_node_left():
    listing = ApartmentListing()
    apt1 = Apartment("New Jersey", 1200, 2, 3000)
    apt2 = Apartment("Los Gatos", 1300, 3, 3500)
    listing.add_apartment(apt1)
    listing.add_apartment(apt2)
    result = listing._find_node(listing.root, "LOS GATOS", 1300)
    assert result.location == "LOS GATOS"
    assert result.size == 1300

def test_find_node_right():
    listing = ApartmentListing()
    apt1 = Apartment("Los Angeles", 1300, 3, 3500)
    apt2 = Apartment("New York", 1200, 2, 3000)
    listing.add_apartment(apt1)
    listing.add_apartment(apt2)
    result = listing._find_node(listing.root, "NEW YORK", 1200)
    assert result.location == "NEW YORK"
    assert result.size == 1200

def test_find_node_match():
    listing = ApartmentListing()
    apt1 = Apartment("New York", 1200, 2, 3000)
    listing.add_apartment(apt1)
    result = listing._find_node(listing.root, "NEW YORK", 1200)
    assert result.location == "NEW YORK"
    assert result.size == 1200

# Test for preorder and _preorder helper method
def test_preorder():
    listing = ApartmentListing()
    apt1 = Apartment("New York", 1200, 2, 3000)
    apt2 = Apartment("Los Angeles", 1300, 3, 3500)
    apt3 = Apartment("Chicago", 900, 1, 1500)
    listing.add_apartment(apt1)
    listing.add_apartment(apt2)
    listing.add_apartment(apt3)
    assert listing.preorder() == str(apt1) + "\n" + str(apt2) + "\n" + str(apt3) + "\n"


#Test for inorder and _inorder helper method
def test_inorder():
    listing = ApartmentListing()
    apt1 = Apartment("New York", 1200, 2, 3000)
    apt2 = Apartment("Los Angeles", 1300, 3, 3500)
    apt3 = Apartment("Chicago", 900, 1, 1500)
    apt4 = Apartment("Boston", 1000, 1, 1800)

    listing.add_apartment(apt1)
    listing.add_apartment(apt2)
    listing.add_apartment(apt3)
    listing.add_apartment(apt4)
    
    expected = (
        str(apt4) + "\n" +
        str(apt3) + "\n" +
        str(apt2) + "\n" +
        str(apt1) + "\n"
    )
    
    assert listing.inorder() == expected

def test_inorder_empty():
    listing = ApartmentListing()
    assert listing.inorder() == ""

def test_inorder_single_node():
    listing = ApartmentListing()
    apt1 = Apartment("New York", 1200, 2, 3000)
    listing.add_apartment(apt1)
    assert listing.inorder() == str(apt1) + "\n"

def test_inorder_multiple_apartments_same_node():
    listing = ApartmentListing()
    apt1 = Apartment("New York", 1200, 2, 3000)
    apt2 = Apartment("New York", 1200, 2, 3200)
    listing.add_apartment(apt1)
    listing.add_apartment(apt2)
    assert listing.inorder() == str(apt1) + "\n" + str(apt2) + "\n"

# Test for postorder and _postorder helper method
def test_postorder():
    listing = ApartmentListing()
    apt1 = Apartment("New York", 1200, 2, 3000)
    apt2 = Apartment("Los Angeles", 1300, 3, 3500)
    apt3 = Apartment("Chicago", 900, 1, 1500)
    listing.add_apartment(apt1)
    listing.add_apartment(apt2)
    listing.add_apartment(apt3)
    assert listing.postorder() == str(apt3) + "\n" + str(apt2) + "\n" + str(apt1) + "\n"


# Test for get_best_apartment method
def test_get_best_apartment():
    listing = ApartmentListing()
    apt1 = Apartment("Newport", 1200, 2, 3000)
    apt2 = Apartment("Newport", 1200, 3, 3500)
    apt3 = Apartment("Newport", 1200, 2, 3200)
    listing.add_apartment(apt1)
    listing.add_apartment(apt2)
    listing.add_apartment(apt3)
    best_apartment = listing.get_best_apartment("Newport", 1200)
    assert best_apartment == apt2

def test_get_best_apartment_no_apartments():
    listing = ApartmentListing()
    best_apartment = listing.get_best_apartment("Newport", 1200)
    assert best_apartment is None

def test_get_best_apartment_single_apartment():
    listing = ApartmentListing()
    apt1 = Apartment("Newport", 1200, 2, 3000)
    listing.add_apartment(apt1)
    best_apartment = listing.get_best_apartment("Newport", 1200)
    assert best_apartment == apt1

def test_get_best_apartment_multiple_apartments_different_bedrooms():
    listing = ApartmentListing()
    apt1 = Apartment("Newport", 1200, 2, 3000)
    apt2 = Apartment("Newport", 1200, 3, 3500)
    listing.add_apartment(apt1)
    listing.add_apartment(apt2)
    best_apartment = listing.get_best_apartment("Newport", 1200)
    assert best_apartment == apt2

def test_get_best_apartment_multiple_apartments_same_bedrooms_different_rent():
    listing = ApartmentListing()
    apt1 = Apartment("Newport", 1200, 2, 3000)
    apt2 = Apartment("Newport", 1200, 2, 3500)
    listing.add_apartment(apt1)
    listing.add_apartment(apt2)
    best_apartment = listing.get_best_apartment("Newport", 1200)
    assert best_apartment == apt2


# Test for get_worst_apartment method
def test_get_worst_apartment_single():
    listing = ApartmentListing()
    apt1 = Apartment("Newport", 1200, 2, 3000)
    listing.add_apartment(apt1)
    worst_apartment = listing.get_worst_apartment("Newport", 1200)
    assert worst_apartment == apt1

def test_get_worst_apartment_multiple():
    listing = ApartmentListing()
    apt1 = Apartment("Newport", 1200, 2, 3000)
    apt2 = Apartment("Newport", 1200, 3, 3500)
    apt3 = Apartment("Newport", 1200, 1, 3200)
    apt4 = Apartment("Newport", 1200, 2, 2800)
    listing.add_apartment(apt1)
    listing.add_apartment(apt2)
    listing.add_apartment(apt3)
    listing.add_apartment(apt4)
    worst_apartment = listing.get_worst_apartment("Newport", 1200)
    assert worst_apartment == apt3

def test_get_worst_apartment_equal_bedrooms():
    listing = ApartmentListing()
    apt1 = Apartment("Newport", 1200, 2, 3000)
    apt2 = Apartment("Newport", 1200, 2, 2500)
    apt3 = Apartment("Newport", 1200, 2, 3200)
    listing.add_apartment(apt1)
    listing.add_apartment(apt2)
    listing.add_apartment(apt3)
    worst_apartment = listing.get_worst_apartment("Newport", 1200)
    assert worst_apartment == apt2

def test_get_worst_apartment_no_apartment():
    listing = ApartmentListing()
    worst_apartment = listing.get_worst_apartment("Newport", 1200)
    assert worst_apartment is None

def test_get_worst_apartment_different_locations():
    listing = ApartmentListing()
    apt1 = Apartment("Newport", 1200, 2, 3000)
    apt2 = Apartment("Los Angeles", 1300, 3, 3500)
    apt3 = Apartment("Boston", 900, 1, 1500)
    listing.add_apartment(apt1)
    listing.add_apartment(apt2)
    listing.add_apartment(apt3)
    worst_apartment = listing.get_worst_apartment("Newport", 1200)
    assert worst_apartment == apt1
    worst_apartment = listing.get_worst_apartment("Los Angeles", 1300)
    assert worst_apartment == apt2
    worst_apartment = listing.get_worst_apartment("Boston", 900)
    assert worst_apartment == apt3
    

def test_get_total_listing_price():
    listing = ApartmentListing()
    apt1 = Apartment("Newport", 1200, 2, 3000)
    apt2 = Apartment("Los Gatos", 1300, 3, 3500)
    apt3 = Apartment("Boston", 900, 1, 1500)
    listing.add_apartment(apt1)
    listing.add_apartment(apt2)
    listing.add_apartment(apt3)
    total_price = listing.get_total_listing_price()
    assert total_price == 3000 + 3500 + 1500