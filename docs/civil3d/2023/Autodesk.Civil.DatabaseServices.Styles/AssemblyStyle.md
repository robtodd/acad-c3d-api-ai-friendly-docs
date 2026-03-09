Used to control the visual style of an Assembly object.

**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public sealed class AssemblyStyle : StyleBase
```

#### Visual Basic

```
Public NotInheritable Class AssemblyStyle _
	Inherits StyleBase
```

#### Visual C++

```
public ref class AssemblyStyle sealed : public StyleBase
```

## Examples

CopyC#

```
 1// Add a new assembly style to the document:
 2ObjectId objId = doc.Styles.AssemblyStyles.Add("Style1");
 3AssemblyStyle oAssemblyStyle = ts.GetObject(objId, OpenMode.ForWrite) as AssemblyStyle;
 4objId = oAssemblyStyle.MarkerStyleAtMainBaselineId;
 5MarkerStyle oMarker = ts.GetObject(objId, OpenMode.ForWrite) as MarkerStyle;
 6oMarker.CustomMarkerStyle = CustomMarkerType.CustomMarkerX;
 7oMarker.MarkerDisplayStylePlan.Color = Color.FromColorIndex(ColorMethod.ByAci, 10); // red
 8oMarker.MarkerDisplayStylePlan.Visible = true;
 9
10ts.Commit();
```

## Inheritance Hierarchy

System.Object\
  System.MarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServices.DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.Styles.StyleBase](StyleBase.md)\
                Autodesk.Civil.DatabaseServices.Styles.AssemblyStyle\

## See Also

[AssemblyStyle Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/1227544d-d438-7700-64cf-127ec698ffbf.htm)

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
