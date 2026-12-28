(set-logic ALL)

(declare-datatypes ((PurchaseStatus 0) (AisleClassification 0) (GroceryClosedVersion1 0) (GroceryClosedVersion2 0)) (
  ((Needed) (Purchased))
  ((Uncategorized) (Produce) (RefrigeratedDairy) (Bakery) (PantryDryGoods))
  ((make_grocery_version_1
    (version_1_identifier String)
    (version_1_item_name String)
    (version_1_quantity_units Int)
    (version_1_purchase_status PurchaseStatus)))
  ((make_grocery_version_2
    (version_2_identifier String)
    (version_2_item_name String)
    (version_2_quantity_units Int)
    (version_2_purchase_status PurchaseStatus)
    (version_2_aisle_classification AisleClassification)))
))

(define-fun valid_grocery_version_1 ((record_version_1 GroceryClosedVersion1)) Bool
  (and (>= (str.len (version_1_identifier record_version_1)) 8)
       (<= (str.len (version_1_identifier record_version_1)) 36)
       (>= (str.len (version_1_item_name record_version_1)) 1)
       (<= (str.len (version_1_item_name record_version_1)) 128)
       (>= (version_1_quantity_units record_version_1) 1)
       (<= (version_1_quantity_units record_version_1) 10000)))

(define-fun valid_grocery_version_2 ((record_version_2 GroceryClosedVersion2)) Bool
  (and (>= (str.len (version_2_identifier record_version_2)) 8)
       (<= (str.len (version_2_identifier record_version_2)) 36)
       (>= (str.len (version_2_item_name record_version_2)) 1)
       (<= (str.len (version_2_item_name record_version_2)) 128)
       (>= (version_2_quantity_units record_version_2) 1)
       (<= (version_2_quantity_units record_version_2) 10000)))

(define-fun lens_upcast_version_1_to_version_2 ((record_version_1 GroceryClosedVersion1)) GroceryClosedVersion2
  (make_grocery_version_2
    (version_1_identifier record_version_1)
    (version_1_item_name record_version_1)
    (version_1_quantity_units record_version_1)
    (version_1_purchase_status record_version_1)
    Uncategorized))

(define-fun lens_get_version_1 ((stored_version_2 GroceryClosedVersion2)) GroceryClosedVersion1
  (make_grocery_version_1
    (version_2_identifier stored_version_2)
    (version_2_item_name stored_version_2)
    (version_2_quantity_units stored_version_2)
    (version_2_purchase_status stored_version_2)))

(define-fun lens_put_version_1 ((stored_version_2 GroceryClosedVersion2) (edited_version_1 GroceryClosedVersion1)) GroceryClosedVersion2
  (make_grocery_version_2
    (version_1_identifier edited_version_1)
    (version_1_item_name edited_version_1)
    (version_1_quantity_units edited_version_1)
    (version_1_purchase_status edited_version_1)
    (version_2_aisle_classification stored_version_2)))

;; [PREMISES_END]
(declare-const stored_record GroceryClosedVersion2)
(declare-const first_edit GroceryClosedVersion1)
(declare-const second_edit GroceryClosedVersion1)
(assert (valid_grocery_version_2 stored_record))
(assert (valid_grocery_version_1 first_edit))
(assert (valid_grocery_version_1 second_edit))

;; [NEGATED_CONJECTURE_BEGIN]
(assert (not (and
  (= (lens_get_version_1 (lens_put_version_1 stored_record first_edit)) first_edit)
  (= (lens_put_version_1 stored_record (lens_get_version_1 stored_record)) stored_record)
  (= (lens_put_version_1 (lens_put_version_1 stored_record first_edit) second_edit)
     (lens_put_version_1 stored_record second_edit))
  (valid_grocery_version_1 (lens_get_version_1 stored_record))
  (valid_grocery_version_2 (lens_upcast_version_1_to_version_2 first_edit))
  (valid_grocery_version_2 (lens_put_version_1 stored_record first_edit))
)))
(check-sat)
