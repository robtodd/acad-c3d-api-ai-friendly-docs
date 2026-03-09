The construction site abstraction containing parcels and alignments.
**Note:**
Alignments are generally associated with a site. An alignment interacts with objects on a site in two ways:
If an alignment exists on a site with parcels, the alignment will subdivide any parcels it crosses over. If one or more alignments on a site form a closed region, a parcel will be created from the region.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public sealed class Site : Entity
```

#### Visual Basic

```
Public NotInheritable Class Site _
	Inherits Entity
```

#### Visual C++

```
public ref class Site sealed : public Entity
```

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
                    Autodesk.Civil.DatabaseServices.Site\

## See Also

[Site Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/6bcac12e-e7a7-3043-3aa3-095fa00a3aab.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
