The drawing shape used to represent items such as manholes, catch basins, and headwalls used in utility networks. A Structure connects pipes together to form a pipe network.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public sealed class Structure : Part
```

#### Visual Basic

```
Public NotInheritable Class Structure _
	Inherits Part
```

#### Visual C++

```
public ref class Structure sealed : public Part
```

## Remarks

Structures represent physical objects such as manholes, catch basins, and headwalls. Any number of Pipe objects can connect with a Structure. A Structure is created by using the AddStructure () method in a Network object.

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
                      [Autodesk.Civil.DatabaseServices.Part](Part.md)\
                        Autodesk.Civil.DatabaseServices.Structure\

## See Also

[Structure Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/38279a53-92ca-0c47-8ab9-b9d0e117707f.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
