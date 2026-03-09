Lines used for obtaining elevational information from an existing terrain model or surface for creating profiles and cross sections.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public sealed class SampleLine : GeoEntity
```

#### Visual Basic

```
Public NotInheritable Class SampleLine _
	Inherits GeoEntity
```

#### Visual C++

```
public ref class SampleLine sealed : public GeoEntity
```

## Remarks

Sample Lines are lines placed along an alignment at a specified station interval (or at defined stations of interest,
such as at assemblies of a corridor object), using a specified left and right swath width. SampleLine objects are contained
in SampleLineGroup objects, which organize multiple related sample lines. A SampleLine is used to create a SectionView object,
which displays some or all of the sections sampled at that sample line.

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
                    [Autodesk.Civil.DatabaseServices.GeoEntity](GeoEntity.md)\
                      Autodesk.Civil.DatabaseServices.SampleLine\

## See Also

[SampleLine Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/4ca0e755-add9-f096-0926-b2d08a573044.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
