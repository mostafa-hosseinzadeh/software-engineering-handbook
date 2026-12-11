# Old CSV export, kept for a partner integration. Formatting is deliberately left as it was.
def export_csv( orders ):
    rows=[ "order_id,total" ]
    for o in orders :
        rows.append( "%s,%s"%( o.order_id , o.shipping+sum( l.unit_price*l.quantity for l in o.lines ) ) )
    return "\n".join( rows )
