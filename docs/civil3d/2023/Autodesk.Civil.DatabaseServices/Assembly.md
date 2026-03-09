Pattern for the cross section of a corridor. Made up of multiple Subassembly objects.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public sealed class Assembly : GeoEntity
```

#### Visual Basic

```
Public NotInheritable Class Assembly _
	Inherits GeoEntity
```

#### Visual C++

```
public ref class Assembly sealed : public GeoEntity
```

## Remarks

An assembly is a pattern for the cross section of a corridor at a particular station. An assembly consists of a connected
set of subassemblies (Subassembly objects), each of which are linked to a centerpoint or to other subassemblies. When an
Assembly is used to define the cross-section of a corridor, a series of applied assemblies (an object of type AppliedAssembly)
is added to the corridor. Each applied assembly consists of a collection of applied subassemblies.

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
                      Autodesk.Civil.DatabaseServices.Assembly\

## See Also

[Assembly Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/3954f622-597c-036e-ef8e-b51972b1a59b.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
