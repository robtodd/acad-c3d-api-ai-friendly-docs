The Alignment class. Alignment objects can represent centerlines, lanes, shoulders, right-of-ways,
or construction baselines.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public sealed class Alignment : Feature
```

#### Visual Basic

```
Public NotInheritable Class Alignment _
	Inherits Feature
```

#### Visual C++

```
public ref class Alignment sealed : public Feature
```

## Remarks

Creating and defining the horizontal alignment is one of the first steps
in roadway, railroad, or site design.
**Note:** Sites are usually associated with a site, though you can create a "siteless" alignment and then associate it
with a site later. This may be useful if you want to create and manipulate an alignment that doesn't interact
with objects in an associated site. An alignment on a site interacts with objects in the site in two ways:

1. If an alignment exists on a site with parcels, the alignment will subdivide any parcels it crosses over.
2. If one or more alignments on a site form a closed region, a parcel will be created from the region.

## Inheritance Hierarchy

System.Object\
  System.MarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            Entity\
              Curve\
                Entity\
                  [Autodesk.Civil.DatabaseServices.Entity](Entity.md)\
                    [Autodesk.Civil.DatabaseServices.Feature](Feature.md)\
                      Autodesk.Civil.DatabaseServices.Alignment\

## See Also

[Alignment Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/5fb37cb9-9811-3f98-343e-1d6098fc849a.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
